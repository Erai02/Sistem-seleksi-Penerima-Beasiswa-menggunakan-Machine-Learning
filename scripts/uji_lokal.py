"""NF02/NF03: ukur di Chromium pada SQLite dan model fixture yang dibuang sesudah uji.

Dari root: python -m scripts.uji_lokal (perlu Playwright dan Chrome lokal).
Tidak memakai konfigurasi DB, model, akun, dataset atau server riset.
"""
import hashlib
import json
import logging
import platform
import random
import secrets
import sys
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from time import perf_counter

from playwright.sync_api import sync_playwright  # pyright: ignore[reportMissingImports]  # dependency QA opsional
from werkzeug.security import generate_password_hash
from werkzeug.serving import make_server

from app import create_app
from app.store import User, run_model, add_records, db, spec


@contextmanager
def serving(app):
    server = make_server('127.0.0.1', 0, app)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f'http://127.0.0.1:{server.server_port}'
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
        with app.app_context():
            db.session.remove()
            db.engine.dispose()


def snapshot(app, ident):
    with app.app_context():
        archive = db.session.get(run_model(), ident)
        assert archive is not None and archive.has_results
        value = json.dumps(archive.payload, sort_keys=True, allow_nan=False).encode()
        return (archive.id, len(archive.payload['rows']), hashlib.sha256(value).hexdigest())


def login(page, base, pwd):
    page.goto(base + '/login')
    page.locator('[name=username]').fill('qa_penilai')
    page.locator('[name=password]').fill(pwd)
    page.get_by_role('button', name='Masuk').click()
    page.wait_for_url('**/dashboard')


def painted(page):
    page.evaluate('() => new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)))')


def main():
    logging.getLogger('werkzeug').setLevel(logging.ERROR)
    with TemporaryDirectory(prefix='spk-nf-fixture-') as directory, sync_playwright() as pw:
        root = Path(directory)
        config = {'SCHEMA_RELATIONAL': True, 'SQLALCHEMY_DATABASE_URI': 'sqlite:///' + (root/'qa.sqlite3').as_posix(),
                  'MODEL_DIR': str(root/'models'), 'SECRET_KEY': secrets.token_hex(32),
                  'SESSION_COOKIE_SECURE': False}
        app = create_app(config)
        runner = app.test_cli_runner()
        assert runner.invoke(args=['init-db']).exit_code == 0
        rng = random.Random(910)
        pwd = secrets.token_urlsafe(24)
        with app.app_context():
            cols = spec()
            controls = []
            for i in range(60):
                vals = [rng.choice(['2.8','3.1','3.3','3.6','3.9']), rng.choice(['100','1500000','2400000','4200000','6000000']),
                        str(rng.randint(1,6)), rng.choice([r['value'] for r in cols[3]['scales']]),
                        rng.choice([r['value'] for r in cols[4]['scales']])]
                controls.append((f'QA{i:03d}', dict(zip([c['code'] for c in cols], vals))))
            add_records(controls)
            akun = User()
            akun.username, akun.role, akun.password_hash = 'qa_penilai', 'penilai', generate_password_hash(pwd)
            db.session.add(akun)
            db.session.commit()
        run = runner.invoke(args=['train','--seed','88'])
        assert run.exit_code == 0, run.output
        browser = pw.chromium.launch(channel='chrome')
        page = browser.new_page(viewport={'width': 1280, 'height': 800})
        times = {'wp_ms': [], 'prediksi_ms': []}
        with serving(app) as base:
            login(page, base, pwd)
            page.goto(base+'/wp')
            for i in range(6):
                t = perf_counter()
                page.get_by_role('button', name='Hitung dan simpan WP').click()
                page.get_by_role('heading', name=f'Perhitungan #{i+1}', exact=True).wait_for()
                assert page.locator('section.panel table').last.locator('tbody tr').count() == 60
                painted(page)
                if i: times['wp_ms'].append(round((perf_counter()-t)*1000, 2))
            page.goto(base+'/prediksi')
            for i in range(6):
                vals=controls[i][1]
                for k in ('C1','C2','C3'): page.locator(f'[name={k}]').fill(vals[k])
                for k in ('C4','C5'): page.locator(f'[name={k}]').select_option(label=vals[k])
                t = perf_counter()
                with page.expect_navigation():
                    page.get_by_role('button', name='Lihat prediksi').click()
                page.locator('section[role=status] h2').wait_for()
                painted(page)
                if i: times['prediksi_ms'].append(round((perf_counter()-t)*1000, 2))
            before = snapshot(app, 6)
        # Bangun ulang aplikasi pada port baru dengan DB persisten yang sama, tanpa model.
        fresh = create_app(dict(config, MODEL_DIR=str(root/'tanpa-model')))
        with serving(fresh) as base:
            assert page.goto(base+'/').status == 200
            login(page, base, pwd)
            page.goto(base+'/wp?run=6'); page.get_by_role('heading', name='Perhitungan #6', exact=True).wait_for()
            assert page.locator('section.panel table').last.locator('tbody tr').count() == 60
            page.goto(base+'/prediksi'); assert page.get_by_role('button', name='Lihat prediksi').is_disabled()
            assert 'Belum dilatih' in page.locator('main').inner_text()
            assert before == snapshot(fresh, 6)
        print(json.dumps(dict(fixture='60 x 5; satu pengguna, 1 pemanasan + 5 pengukuran; bukan UAT',
                              python=sys.version.split()[0], os=platform.system(), chrome=browser.version, **times,
                              wp_lulus=max(times['wp_ms'])<=5000, prediksi_lulus=max(times['prediksi_ms'])<=2000,
                              restart={'id':before[0], 'rows':before[1], 'hash_sama':True, 'model_absen_ditolak':True}), indent=2))
        browser.close()


if __name__ == '__main__':
    main()
