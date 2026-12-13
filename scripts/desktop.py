"""Local Windows desktop launcher. No runtime state belongs in the checkout."""
import hashlib
import os
from pathlib import Path
import stat
import tempfile
from contextlib import closing, contextmanager

ROOT = Path(__file__).absolute().parents[1]


def local(path):
    """Reject redirected/shared paths, including junctions and linked DB sidecars."""
    path = Path(path)
    if not path.is_absolute() or '..' in path.parts or path.anchor.startswith(('\\\\', '//')):
        raise ValueError('Gunakan path absolut pada drive lokal.')
    if os.name == 'nt':
        from ctypes import windll
        if windll.kernel32.GetDriveTypeW(path.anchor) != 3:
            raise ValueError('Gunakan drive lokal.')
    for part in (*reversed(path.parents), path):
        try:
            st = part.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(st.st_mode) or getattr(st, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
                or (stat.S_ISREG(st.st_mode) and st.st_nlink != 1)):
            raise ValueError('Link pada lokasi desktop tidak diizinkan.')
    return path


def state_for(project):
    project = local(project).resolve(strict=True)
    base = local(os.environ.get('BEASISWA_DATA_HOME') or os.environ.get('LOCALAPPDATA', ''))
    # Windows profiles can themselves be Git checkouts. Keep the previous sibling
    # location for installations that already used it on those machines.
    if not os.environ.get('BEASISWA_DATA_HOME') and not base.is_relative_to(project) and any(
            (parent / '.git').exists() for parent in (base, *base.parents)):
        base = project.parent
    tag = hashlib.sha256(os.fsencode(os.path.normcase(str(project)))).hexdigest()[:24]
    dest = local(base / 'BeasiswaDesktop' / tag)
    if dest.is_relative_to(project) or project.is_relative_to(dest) or any(
            (p / '.git').exists() for p in (dest, *dest.parents)):
        raise ValueError('Pilih BEASISWA_DATA_HOME di folder lokal pribadi di luar repositori Git.')
    for p in (base / 'BeasiswaDesktop', dest):
        p.mkdir(mode=0o700, parents=True, exist_ok=True)
    return dest


# Reviewed, closed research-v2 database (not a digest supplied by the snapshot).
SOURCE_DB_SHA256 = '75beda136d686a30bdf5705c0a2d0bb6c14655580d0d3f3e9b289235d067f41e'


def database_path(directory):
    db = local(directory / 'web.sqlite3')
    for suffix in ('-wal', '-shm', '-journal'):
        local(db.with_name(db.name + suffix))
    return db


@contextmanager
def initializing(dest):
    # Stage on the same private volume. Windows rename refuses an existing dest.
    # Failed/concurrent initialization cannot replace an existing installation.
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix='init-') as work:
        stage = Path(work) / dest.name
        stage.mkdir(mode=0o700)
        yield stage
        (stage / 'desktop-ready').write_text(dest.name, encoding='ascii')
        stage.rename(dest)


def ready(dest):
    if not dest.exists():
        return False
    if (local(dest / 'desktop-ready').read_text('ascii') != dest.name
            or not database_path(dest).is_file()):
        raise ValueError('Instalasi tidak lengkap; data lama tidak ditimpa.')
    return True


def source_db_bytes(source):
    # No SQLite connection to the source, even in WAL mode. Use pinned bytes only.
    source = local(source)
    if any(Path(str(source) + ext).exists() for ext in ('-wal', '-shm', '-journal')):
        raise ValueError('Gunakan snapshot tertutup yang ditinjau.')
    with source.open('rb') as stream:
        data = stream.read(2**20 + 1)
    if hashlib.sha256(data).hexdigest() != SOURCE_DB_SHA256:
        raise ValueError('SQLite sumber berbeda dari snapshot yang ditinjau.')
    return data


def research_db(source, state):
    data = source_db_bytes(source)
    dest = local(state / 'research')
    if not ready(dest):
        with initializing(dest) as stage:
            target = database_path(stage)
            with target.open('xb') as stream:
                stream.write(data)
    return database_path(dest)


def individual_allowed(state):
    return os.environ.get('BEASISWA_INDIVIDUAL_INSTALL') == state.name


def demo_at(dest):
    from app import create_app
    individual = local(dest / 'individual')
    individual.mkdir(mode=0o700, exist_ok=True)
    return create_app(dict(SCHEMA_RELATIONAL=True, LOCAL_ACCOUNT_MODE=True, DESKTOP_DEMO=True,
        INDIVIDUAL_ENABLED=True, INDIVIDUAL_DIR=str(individual),
        SQLALCHEMY_DATABASE_URI='sqlite:///' + database_path(dest).as_posix(),
        SQLALCHEMY_ENGINE_OPTIONS={'hide_parameters': True}, MODEL_DIR=str(local(dest / 'models'))))


def loopback_site(mode, state):
    """Used only with serve(), which has no configurable bind address."""
    if mode == 'research':
        from app.relational_site import create_app
        from app.research_summary import matching_json_bytes
        from sqlalchemy.engine import make_url
        for key in ('RELATIONAL_SNAPSHOT', 'VALIDATION_SNAPSHOT', 'RELATIONAL_DATABASE_URL'):
            os.environ.pop(key, None)
        target = research_db(ROOT / 'instance/research-v2/web.sqlite3', state)
        dest = local(target.parent / 'individual')
        allowed = individual_allowed(state)
        if allowed:
            dest.mkdir(mode=0o700, exist_ok=True)
        site = create_app(working_db=target, local_accounts=True,
                          individual_enabled=allowed, individual_dir=dest)
        if ('portable_group' not in site.extensions or not site.config.get('LOCAL_ACCOUNT_MODE')
                or matching_json_bytes(site.config['RESEARCH_SUMMARY'], FINAL_SUMMARY_SHA256) is None
                or Path(make_url(site.config['SQLALCHEMY_DATABASE_URI']).database or '') != target):
            raise RuntimeError('Factory riset aman belum tersedia.')
        return site
    if mode != 'demo':
        raise ValueError('Mode tidak dikenal.')
    dest = local(state / 'latihan-v2')
    if not ready(dest):
        from app.relational import initialize
        from app.store import db
        from scripts.portabilitas import seed_demo
        with initializing(dest) as stage, demo_at(stage).app_context():
            try:
                initialize()
                seed_demo()  # fixture only; never called for research or on restart
            finally:
                db.session.remove(); db.engine.dispose()
    return demo_at(dest)


def entry_page(site):
    from app.store import db, User
    with site.app_context():
        return '/setup' if db.session.scalar(db.select(User.id).where(User.role == 'admin').limit(1)) is None else '/login'


def mount_training(site, state, canonical_local_address):
    """Enable an explicit mode switch on the single-threaded local website."""
    from flask import abort, redirect
    from werkzeug.middleware.dispatcher import DispatcherMiddleware
    from app.security import local_account_mode

    prefix = '/latihan'
    dispatcher = DispatcherMiddleware(site.wsgi_app)
    site.wsgi_app = dispatcher
    site.config['TRAINING_SWITCH'] = True

    @site.post('/buka-latihan')
    def open_training():
        # The main site's CSRF check runs before any local data is created.
        if not local_account_mode():
            abort(403)
        demo = dispatcher.mounts.get(prefix)
        if demo is None:
            try:
                demo = loopback_site('demo', state)
            except (OSError, ValueError, RuntimeError):
                abort(503, description='Data latihan lokal belum bisa dibuka. Periksa instalasi latihan.')
            demo.config.update(
                TRUSTED_HOSTS=site.config['TRUSTED_HOSTS'],
                APPLICATION_ROOT=prefix, SESSION_COOKIE_PATH=prefix,
                SESSION_COOKIE_NAME=site.config['SESSION_COOKIE_NAME'] + '_latihan',
                TRAINING_SWITCH=True)
            demo.before_request(canonical_local_address)
            dispatcher.mounts[prefix] = demo
        return redirect(prefix + entry_page(demo), code=303)


def serve(site, entry, *, opener, once=False, training_state=None):
    from flask import redirect, request
    from http.client import HTTPConnection
    from threading import Thread
    from werkzeug.serving import make_server, WSGIRequestHandler

    class Quiet(WSGIRequestHandler):
        def log(self, *args, **kwargs):
            pass  # request targets can contain private identifiers

    # Never probe a port first or trust a service that happens to be listening.
    host = '127.0.0.1'
    server = make_server(host, 0, site, request_handler=Quiet)
    site.config['TRUSTED_HOSTS'] = [host, 'localhost']
    # Cookies are scoped to the host, not the TCP port. Each running server
    # signs its own session and must leave other windows' CSRF cookies alone.
    site.config['SESSION_COOKIE_NAME'] = f'beasiswa_{server.server_port}'

    @site.before_request
    def canonical_local_address():
        if request.method in ('GET', 'HEAD') and request.host.partition(':')[0].lower() == 'localhost':
            path = request.full_path if request.query_string else request.path
            return redirect(f'http://{host}:{server.server_port}{request.script_root}{path}')

    if training_state is not None:
        mount_training(site, training_state, canonical_local_address)

    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        with closing(HTTPConnection(host, server.server_port, timeout=15)) as client:
            client.request('GET', entry)
            if client.getresponse().status != 200:
                raise RuntimeError('Halaman awal lokal belum siap.')
        url = f'http://{host}:{server.server_port}{entry}'
        if not once:
            print(f'Situs lokal: {url} (Ctrl+C untuk berhenti).', flush=True)
        if opener:
            try:
                opener(url)
            except OSError:
                print('Buka alamat situs lokal di atas melalui browser.')
        if not once:
            while worker.is_alive():
                worker.join(0.5)
    finally:
        server.shutdown(); worker.join(); server.server_close()


FINAL_SUMMARY_SHA256 = '8116a08317900210b8d9a088a5c8638b32e6a3c08e43903655277bdb26569259'


def check_research():
    """Read-only preflight; setup never creates/open a research DB or unpickles."""
    from app.research_summary import matching_json_bytes, final_summary_for
    from scripts.portabilitas_riset import desktop_group, PINS, verified
    source = local(ROOT / 'instance/research-v2')
    overlay = local(ROOT / 'instance/validasi-berikut')
    if not source.exists() and not overlay.exists():
        return False
    source_db_bytes(source / 'web.sqlite3')
    if not local(source / 'migration.json').is_file():
        raise ValueError('Penanda migrasi tidak tersedia.')
    run, _, _ = desktop_group(source)
    baseline = verified(source / 'summary.json', 'summary', PINS)
    summary = local(overlay / 'summary.json').read_bytes()
    provenance = local(overlay / 'provenance.json').read_bytes()
    if (matching_json_bytes(summary, FINAL_SUMMARY_SHA256) is None
            or final_summary_for(baseline, summary, run, provenance) is None):
        raise ValueError('Agregat akhir tidak cocok.')
    return True


def main(mode):
    import logging
    import webbrowser
    # Flask exception/access logs can include private SQL parameters or URLs.
    logging.disable(logging.CRITICAL)
    state = state_for(ROOT)
    if mode == 'setup':
        try:
            available = check_research()
        except (ValueError, RuntimeError, OSError) as error:
            print('Lingkungan demo dan tes siap. Pemeriksaan riset gagal.')
            print(error)
            return 2
        print('SETUP siap. Riset cocok.' if available else 'SETUP siap untuk demo dan tes; snapshot riset tidak tersedia.')
        print('Klik RUN_DEMO.bat untuk latihan. Akun latihan terpisah dari akun penelitian.')
        if available:
            print('Klik RUN_WEBSITE.bat, lalu pilih Penelitian atau Latihan di halaman masuk.')
            if not individual_allowed(state):
                print('Khusus eksperimen individual berizin, nilai BEASISWA_INDIVIDUAL_INSTALL:', state.name)
        return 0
    site = loopback_site(mode, state)
    once = os.environ.get('BEASISWA_NONINTERACTIVE') == '1'
    path = entry_page(site)
    serve(site, path, opener=None if once else webbrowser.open, once=once,
          training_state=state if mode == 'research' else None)
    if once:
        print('Halaman lokal siap:', path)
    return 0


if __name__ == '__main__':
    import sys
    sys.path.insert(0, str(ROOT))
    try:
        raise SystemExit(main(sys.argv[1]))
    except KeyboardInterrupt:
        raise SystemExit(130)
    except (ValueError, RuntimeError, FileNotFoundError, PermissionError) as error:
        print(f'Peluncur berhenti. {error}')
        raise SystemExit(2)
    except Exception:
        if sys.argv[1] in ('setup', 'research'):
            print('Ditolak: snapshot research-v2/validasi-berikut, Python/paket, atau salinan kerja tidak lengkap atau tidak cocok. Tidak beralih mode.')
        else:
            print('Demo belum siap. Periksa SETUP.bat dan penyimpanan privat. Data lama tidak dihapus.')
        raise SystemExit(2)
