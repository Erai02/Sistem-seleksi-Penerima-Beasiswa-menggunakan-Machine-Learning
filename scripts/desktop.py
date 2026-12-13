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
    base = local(os.environ.get('LOCALAPPDATA', ''))
    # Some Windows profiles are Git checkouts, including their AppData folder.
    if not base.is_relative_to(project) and any(
            (parent / '.git').exists() for parent in (base, *base.parents)):
        base = project.parent
    tag = hashlib.sha256(os.fsencode(os.path.normcase(str(project)))).hexdigest()[:24]
    dest = local(base / 'BeasiswaDesktop' / tag)
    if dest.is_relative_to(project) or project.is_relative_to(dest) or any(
            (p / '.git').exists() for p in (dest, *dest.parents)):
        raise ValueError('Penyimpanan privat harus di luar repositori.')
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
    return create_app(dict(SCHEMA_RELATIONAL=True, LOCAL_ACCOUNT_MODE=True,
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


def serve(site, entry, *, opener, once=False):
    from http.client import HTTPConnection
    from threading import Thread
    from werkzeug.serving import make_server, WSGIRequestHandler

    class Quiet(WSGIRequestHandler):
        def log(self, *args, **kwargs):
            pass  # request targets can contain private identifiers

    # Never probe a port first or trust a service that happens to be listening.
    host = '127.0.0.1'
    server = make_server(host, 0, site, request_handler=Quiet)
    site.config['TRUSTED_HOSTS'] = [host]
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        with closing(HTTPConnection(host, server.server_port, timeout=15)) as client:
            client.request('GET', entry)
            if client.getresponse().status != 200:
                raise RuntimeError('Halaman awal lokal belum siap.')
        url = f'http://{host}:{server.server_port}{entry}'
        if opener:
            opener(url)
        if not once:
            print(f'Situs lokal: {url} (Ctrl+C untuk berhenti).', flush=True)
            while worker.is_alive():
                worker.join(0.5)
    finally:
        server.shutdown(); worker.join(); server.server_close()


FINAL_SUMMARY_SHA256 = '8116a08317900210b8d9a088a5c8638b32e6a3c08e43903655277bdb26569259'


def check_research():
    """Read-only preflight; setup never creates/open a research DB or unpickles."""
    from app.research_summary import matching_json_bytes, final_summary_for
    from scripts.portabilitas_riset import group, PINS, verified
    source = local(ROOT / 'instance/research-v2')
    overlay = local(ROOT / 'instance/validasi-berikut')
    if not source.exists() and not overlay.exists():
        return False
    source_db_bytes(source / 'web.sqlite3')
    if not local(source / 'migration.json').is_file():
        raise ValueError('Penanda migrasi tidak tersedia.')
    run, _ = group(source, PINS)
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
        available = check_research()
        print('SETUP siap. Riset cocok.' if available else 'SETUP siap untuk demo dan tes; snapshot riset tidak tersedia.')
        print('Instalasi selesai. Tekan tombol apa saja untuk menutup jendela ini.')
        print('Untuk membuka website, klik dua kali salah satu file berikut.')
        print('  RUN_DEMO.bat     - latihan dan tugas individual dengan data contoh')
        if available:
            print('  RUN_WEBSITE.bat  - website penelitian kelompok')
            if not individual_allowed(state):
                print('Website kelompok dapat langsung dibuka. Eksperimen individual dengan data riset memerlukan izin pemilik.')
                print('Jika sudah diizinkan, atur variabel pengguna Windows BEASISWA_INDIVIDUAL_INSTALL =', state.name)
        return 0
    site = loopback_site(mode, state)
    once = os.environ.get('BEASISWA_NONINTERACTIVE') == '1'
    path = entry_page(site)
    serve(site, path, opener=None if once else webbrowser.open, once=once)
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
    except Exception:
        if sys.argv[1] in ('setup', 'research'):
            print('Ditolak: snapshot research-v2/validasi-berikut, Python/paket, atau salinan kerja tidak lengkap atau tidak cocok. Tidak beralih mode.')
        else:
            print('Demo belum siap. Periksa SETUP.bat dan penyimpanan privat. Data lama tidak dihapus.')
        raise SystemExit(2)
