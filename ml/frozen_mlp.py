"""Inference for the fixed 5-12-1 group MLP, without loading a cross-version pickle."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import expit

EXPORT = Path(__file__).with_name('group_mlp.json')
EXPORT_SHA256 = '098b8798f9cb2b64d6ab827e845ba7119afed24dd232aa13c1a1f5ee54062850'


class FrozenMLP:
    def __init__(self, params):
        self.mean = np.asarray(params['mean'])
        self.scale = np.asarray(params['scale'])
        self.hidden, self.output = map(np.asarray, params['weights'])
        self.hidden_bias, self.output_bias = map(np.asarray, params['bias'])

    def predict(self, rows):
        # StandardScaler -> ReLU -> logistic, with the original class order [0, 1].
        x = (np.asarray(rows, dtype=np.float64) - self.mean) / self.scale
        hidden = np.maximum(0, x @ self.hidden + self.hidden_bias)
        probability = expit(hidden @ self.output + self.output_bias)
        return (probability[:, 0] > 0.5).astype(int)


def _read(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError('Parameter MLP berbeda dari ekspor penelitian yang disetujui.')
    bundle = json.loads(data)
    bundle['model'] = FrozenMLP(bundle.pop('params'))
    return bundle


def load_export(run, source_sha256, versions):
    bundle = _read(EXPORT, EXPORT_SHA256)
    if (bundle.pop('source_sha256'), bundle['run_id'], bundle['versions']) != (source_sha256, run, versions):
        raise ValueError('Ekspor MLP tidak sesuai dengan model atau versi pelatihan asal.')
    return bundle


# The 3.13 demo is a deterministic 64-row synthetic fixture. Its randomized
# run ID is the only per-installation field in the original joblib.
DEMO_SOURCE = 'e0197b70793b48fbe35583aa9f63158f9149f113d0d1e7627fc055aaba7b8a2f'
DEMO_EXPORT = '0ce82d54d3b5baf332e7b437927d6350830b12d797987a3161b51761264b3f7a'


def legacy_demo(path, run):
    raw = path.read_bytes()
    marker = run.encode('ascii')
    if raw.count(marker) != 1 or hashlib.sha256(raw.replace(marker, bytes(32))).hexdigest() != DEMO_SOURCE:
        raise ValueError('Model latihan lama tidak cocok dengan contoh sintetis bawaan.')
    bundle = _read(EXPORT.with_name('demo_mlp.json'), DEMO_EXPORT)
    if bundle.pop('source_sha256') != DEMO_SOURCE:
        raise ValueError('Ekspor model latihan berbeda.')
    bundle['run_id'] = run
    return bundle
