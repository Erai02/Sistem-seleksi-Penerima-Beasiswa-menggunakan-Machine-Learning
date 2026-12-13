"""Check the complete discrete input domain against the trusted 3.13 model."""
import hashlib
import itertools
import pytest

from ml import frozen_mlp
from scripts.portabilitas_riset import PINS

RUN = '0870696ed2cf4f8cb0023decaa7ce3fa'
VERSIONS = {'python': '3.13.15', 'sklearn': '1.8.0', 'numpy': '2.5.5'}


def test_group_matches_every_original_score_combination():
    bundle = frozen_mlp.load_export(RUN, PINS['model'], VERSIONS)
    assert bundle['features'] == ['C1', 'C2', 'C3', 'C4', 'C5']
    rows = itertools.product(range(1, 6), repeat=5)
    labels = bytes(int(bundle['model'].predict([row])[0]) for row in rows)
    assert len(labels) == 3125
    assert hashlib.sha256(labels).hexdigest() == '7e84275b545bc114d432cf7e4288c8e726b70f3a69c464011a2db47136eba12b'


def test_export_is_bound_to_verified_source_and_training_versions(tmp_path, monkeypatch):
    for args in [(RUN, 'bad', VERSIONS), ('bad', PINS['model'], VERSIONS), (RUN, PINS['model'], {})]:
        with pytest.raises(ValueError):
            frozen_mlp.load_export(*args)
    changed = tmp_path / 'changed.json'
    changed.write_bytes(frozen_mlp.EXPORT.read_bytes() + b' ')
    monkeypatch.setattr(frozen_mlp, 'EXPORT', changed)
    with pytest.raises(ValueError):
        frozen_mlp.load_export(RUN, PINS['model'], VERSIONS)


def test_legacy_demo_export_matches_all_synthetic_labels_and_rejects_unknown_files(tmp_path):
    bundle = frozen_mlp._read(frozen_mlp.EXPORT.with_name('demo_mlp.json'), frozen_mlp.DEMO_EXPORT)
    rows = list(itertools.product(range(1, 6), repeat=5))
    labels = bytes(int(v) for v in bundle['model'].predict(rows))
    assert hashlib.sha256(labels).hexdigest() == 'f5bc273733845406a1630b8880a244c770e6e0afc17f71e6e18327467085da8f'
    unknown = tmp_path / 'model.joblib'
    unknown.write_bytes(RUN.encode())
    with pytest.raises(ValueError):
        frozen_mlp.legacy_demo(unknown, RUN)
