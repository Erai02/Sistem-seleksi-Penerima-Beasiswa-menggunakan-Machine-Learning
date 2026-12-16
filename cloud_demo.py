"""Isolated public demo of Ruang Beasiswa; no research snapshot or real records."""
import os
import random
import tempfile
from pathlib import Path
from flask import request, abort
from jinja2 import ChoiceLoader, DictLoader
from app import create_app
from app.store import db, add_records, freeze_run, matrix, signature, spec
from app.relational import initialize
from app.modelio import publish
from app.accounts import account_write, add_account
from ml.engine import rank, train

def make_app():
    # Deliberately ephemeral; never open an existing research database.
    root = Path(tempfile.mkdtemp(prefix="ruang-beasiswa-demo-"))
    site = create_app({
        "SCHEMA_RELATIONAL": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///" + (root / "demo.sqlite3").as_posix(),
        "SQLALCHEMY_ENGINE_OPTIONS": {"hide_parameters": True},
        "MODEL_DIR": str(root / "models"),
        "LOCAL_ACCOUNT_MODE": False,
        "INDIVIDUAL_ENABLED": False,
        "SESSION_COOKIE_SECURE": True,
        "SESSION_COOKIE_NAME": "ruang_beasiswa_cloud",
        "RESEARCH_SUMMARY": None,
    })
    site.jinja_env.loader = ChoiceLoader([
        DictLoader({"_desktop_mode.html": '<p><span class="badge-rb badge-muted">DEMO PUBLIK — 64 ALTERNATIF SINTETIS</span></p><p class="small-note">Jangan masukkan data pribadi. Data latihan dan model demo berbeda dari penelitian 110 alternatif; perubahan demo dapat hilang saat layanan dimulai ulang.</p>'}),
        site.jinja_env.loader,
    ])
    with site.app_context():
        initialize()
        rng = random.Random(88)
        choices = (
            ('2.8', '3.1', '3.4', '3.6', '3.9'),
            ('100', '1500000', '2500000', '4100000', '5900000'),
            ('1', '2', '3', '4', '5'),
            ('Tidak ada', 'Tingkat Nasional', 'Tingkat Internasional'),
            ('Tidak mengikuti organisasi', 'Anggota pasif', 'Anggota aktif'),
        )
        keys = ('C1', 'C2', 'C3', 'C4', 'C5')
        add_records([(f'DEMO{i:03d}', {k: rng.choice(v) for k, v in zip(keys, choices)}) for i in range(64)])
        db.session.flush()
        cols = spec()
        codes, scores = matrix(cols)
        bundle, report = train(codes, scores, cols, seed=88)
        run = publish(bundle, dict(report, scope='kelompok', fixture='sintetis'), 'kelompok')
        threshold = bundle['threshold']
        db.session.add(freeze_run(signature(cols), dict(specs=cols,
            rows=rank(codes, scores, cols, threshold), threshold=threshold,
            model_run=run, matrix=dict(zip(codes, scores)), basis='median_model_latih')))
        db.session.commit()
        # No default/weak public credentials. Operator may provision strong passwords via Railway.
        credentials = [('admin', 'admin', os.environ.get('CLOUD_ADMIN_PASSWORD')),
                       ('user', 'penilai', os.environ.get('CLOUD_PENILAI_PASSWORD'))]
        for name, role, password in credentials:
            if password:
                if len(password) < 16 or password in ('admin', 'user'):
                    raise RuntimeError('Cloud staff password must have at least 16 characters.')
                with account_write():
                    add_account(name, role, password, password)
        db.session.remove()

    @site.before_request
    def public_login_budget():
        if request.endpoint == 'web.login' and request.method == 'POST':
            ticket, retry = site.extensions['local_login_budget'].reserve()
            if retry:
                abort(429, description='Terlalu banyak percobaan masuk. Coba lagi nanti.')

    @site.get('/healthz')
    def healthz():
        return {'status': 'ok', 'mode': 'synthetic-demo'}

    return site

app = make_app()
