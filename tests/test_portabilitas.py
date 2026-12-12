"""Kontrol sintetis saja. Tidak membuka instance penelitian."""
from importlib.util import find_spec

import pytest


def test_kosong_terisolasi(tmp_path, monkeypatch):
    assert find_spec('scripts.portabilitas'), 'CLI portabilitas belum tersedia'
    from scripts import portabilitas as p
    from app.store import Criterion, Student, User, db
    monkeypatch.setattr(p, 'INSTANCE', tmp_path / 'instance')
    monkeypatch.setenv('DATABASE_URL', 'sqlite:///salah.sqlite3')
    monkeypatch.setenv('RELATIONAL_SNAPSHOT', 'research-v2')
    with pytest.raises(ValueError):
        p.kosong_app()
    p.install('kosong')
    site = p.kosong_app()
    assert site.test_client().get('/prediksi').status_code == 200
    with site.app_context():
        assert Criterion.query.count() == 5
        assert Student.query.count() == User.query.count() == 0
        assert not (p.INSTANCE / 'research-v2').exists()
        db.engine.dispose()
    with pytest.raises(FileExistsError):
        p.install('kosong')


def test_demo_reproducible_autoportant(tmp_path, monkeypatch):
    from scripts import portabilitas as p
    from app.modelio import active_bundle
    from app.store import db, matrix, User, run_model
    from ml.engine import predict

    def generate(parent):
        monkeypatch.setattr(p, 'INSTANCE', parent)
        p.install('demo')
        site = p.demo_app()
        assert site.test_client().get('/prediksi').status_code == 200
        with site.app_context():
            codes, scores = matrix()
            assert len(codes) == 64 and all(c.startswith('DEMO') for c in codes)
            assert User.query.count() == 0
            bundle = active_bundle()
            assert bundle is not None and bundle['cohort'] == 'kelompok'
            assert len(run_model().query.one().payload['rows']) == len(codes)
            result = (codes, scores, bundle['threshold'], predict(bundle, scores[0], bundle['specs']))
            db.engine.dispose()
        return result

    assert generate(tmp_path / 'one') == generate(tmp_path / 'two')


@pytest.fixture
def synthetic_copy(tmp_path, monkeypatch):
    import hashlib
    import json
    from scripts import portabilitas as p
    from app.store import signature, db
    monkeypatch.setattr(p, 'INSTANCE', tmp_path / 'instance')
    p.install('demo')
    source = p.directory('demo')
    run = (source / 'models/active').read_text()
    metrics = source / 'models' / run / 'metrics.json'
    cm = dict(labels=[0, 1], n=2, confusion_matrix=[[1, 0], [0, 1]])
    summary = dict(n_valid=64, runs=dict(kelompok=run, validasi='0'*32), ignored='DO_NOT_EXPORT',
                   validation=dict(n_valid=2, n_matched=2, n_submitted=3, n_pool=62, n_fit=43,
                                   overlap=0, wp=cm, ml=cm, extra='DO_NOT_EXPORT'))
    (source / 'summary.json').write_text(json.dumps(summary))
    (source / 'backup-v1.sqlite3').write_bytes(b'DO_NOT_EXPORT')
    (metrics.parent / 'split-30.csv').write_text('DO_NOT_EXPORT')
    hashes = {key: hashlib.sha256(path.read_bytes()).hexdigest() for key, path in dict(
        active=source/'models/active', model=metrics.parent/'model.joblib', metrics=metrics,
        summary=source/'summary.json').items()}
    with p.demo_app().app_context():
        sig = signature()
        db.engine.dispose()
    from scripts import portabilitas_riset as r
    monkeypatch.setattr(r, 'PINS', hashes)
    blobs = r.inference_files(source)
    names = {'active':'active','metrics.json':'metrics','summary.json':'summary','model.joblib':'model'}
    monkeypatch.setattr(r, 'MINIMAL_PINS', {names[k.name]: hashlib.sha256(v).hexdigest() for k,v in blobs.items()})
    # Receiver gets only the model + aggregate package. Extra files must never be copied.
    package = tmp_path/'package'
    r.prepare_minimal(source,package,authorized=True)
    for name in ('backup-v1.sqlite3', 'web.sqlite3'):
        (package/name).write_bytes(b'DO_NOT_EXPORT')
    (package/'models'/run/'split-30.csv').write_text('DO_NOT_EXPORT')
    return package, run, hashes, sig


def test_restore_terbatas(tmp_path, monkeypatch, synthetic_copy):
    import json
    from scripts import portabilitas as p
    from scripts import portabilitas_riset as r
    from app.store import Student, Assessment, Prediction, User, run_model, db
    from app.modelio import active_bundle
    from app.research_summary import validation_for
    source, run, hashes, sig = synthetic_copy
    monkeypatch.setattr(r, 'PINS', hashes)
    monkeypatch.setattr(r, 'SIGNATURE', sig)
    with pytest.raises(ValueError):
        p.restore(source, authorized=False)
    p.restore(source, authorized=True)
    target = p.directory('riset')
    files = {f.relative_to(target).as_posix() for f in target.rglob('*') if f.is_file()}
    assert files == {'ready', 'web.sqlite3', 'summary.json', 'models/active',
                     f'models/{run}/model.joblib', f'models/{run}/metrics.json'}
    assert not (target/'web.sqlite3').read_bytes() == (source/'web.sqlite3').read_bytes()
    assert 'DO_NOT_EXPORT' not in (target/'summary.json').read_text()
    assert json.loads((target/'summary.json').read_text())['n_valid'] == 64
    site = p.riset_app()
    assert site.test_client().get('/prediksi').status_code == 200
    with site.app_context():
        assert all(t.query.count() == 0 for t in (User, Student, Prediction, Assessment, run_model()))
        assert active_bundle()['run_id'] == run
        assert validation_for(target/'summary.json', run)['n'] == 2
        db.engine.dispose()
    with pytest.raises(FileExistsError):
        p.restore(source, authorized=True)
    (target/'models'/run/'model.joblib').write_bytes(b'changed')
    with pytest.raises(ValueError):
        p.riset_app()


def test_riset_berjalan_dari_paket_yang_sudah_diperiksa(monkeypatch, synthetic_copy):
    from app.modelio import active_bundle, compatible_bundle
    from app.store import db
    from scripts import portabilitas as p
    source, run, _, sig = synthetic_copy
    monkeypatch.setattr(p.riset, 'SIGNATURE', sig)
    p.restore(source, authorized=True)
    site = p.riset_app()
    target = p.directory('riset')
    # Lepas salinan fixture setelah startup; inferensi tidak perlu akses ke paket lagi.
    for path in ('models/active', f'models/{run}/model.joblib', f'models/{run}/metrics.json', 'summary.json'):
        (target/path).unlink()
    with site.app_context():
        bundle = active_bundle()
        assert bundle is not None and bundle['run_id'] == run
        assert compatible_bundle('f'*32, 'validasi') is None
        db.engine.dispose()
    with pytest.raises(ValueError):
        p.riset_app()


def test_path_drive_jaringan_ditolak(tmp_path, monkeypatch):
    import sys
    if sys.platform != 'win32':
        pytest.skip('Klasifikasi drive ini khusus Windows.')
    from ctypes import windll
    from scripts import portabilitas_riset as r
    monkeypatch.setattr(windll.kernel32, 'GetDriveTypeW', lambda root: 4)  # DRIVE_REMOTE
    with pytest.raises(ValueError, match='drive lokal'):
        r.local(tmp_path / 'paket')


def test_artefak_rusak_ditolak_sebelum_pemulihan(monkeypatch, synthetic_copy):
    from scripts import portabilitas as p
    from scripts import portabilitas_riset as r
    source, run, hashes, sig = synthetic_copy
    monkeypatch.setattr(r, 'PINS', hashes)
    monkeypatch.setattr(r, 'SIGNATURE', sig)
    for path in [source/'models/active', source/'summary.json', source/'models'/run/'metrics.json',
                 source/'models'/run/'model.joblib']:
        saved = path.read_bytes()
        path.write_bytes(b'../tidak-boleh')
        with pytest.raises(ValueError):
            p.restore(source, authorized=True)
        assert not p.directory('riset').exists()
        path.write_bytes(saved)


