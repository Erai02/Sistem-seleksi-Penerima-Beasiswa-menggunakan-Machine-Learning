"""Harness guardrails. Synthetic files and HTTP response fragments ONLY."""
from importlib.util import find_spec

import pytest


def qa():
    assert find_spec('scripts.qa_local_research'), 'local acceptance harness is missing'
    from scripts import qa_local_research
    return qa_local_research


def test_code_only_stage(tmp_path):
    q = qa()
    root = tmp_path / 'src'; root.mkdir()
    for name in q.CODE:
        p = root / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text('# test')
    for name in ['.env', '.beasiswa-install-id', 'app/other.py', 'instance/web.sqlite3', 'research-private/active']:
        p = root / name; p.parent.mkdir(exist_ok=True); p.write_text('synthetic canary')
    dest = tmp_path / 'new'; q.stage(root, dest)
    assert {p.relative_to(dest).as_posix() for p in dest.rglob('*') if p.is_file()} == set(q.CODE)
    with pytest.raises((OSError, ValueError, q.Rejected)):
        q.stage(root, dest)


@pytest.mark.parametrize('url', ['https://127.0.0.1:123/login', 'http://localhost:123/login',
                                 'http://127.0.0.1:123/login?unexpected', 'http://127.0.0.1:65536/login'])
def test_server_discovery_only_uses_announced_direct_loopback(url):
    q = qa()
    assert q.announced('Situs lokal: ' + url + ' (Ctrl+C untuk berhenti).') is None
    assert q.announced('Situs lokal: http://127.0.0.1:1234/login (Ctrl+C untuk berhenti).') == 1234


def test_no_individual_on_source_or_outside_disposable_state(tmp_path):
    q = qa()
    box = tmp_path/'new'; box.mkdir()
    for root, state in [(q.ROOT, box/'local/BeasiswaDesktop'/'a'),
                        (box/'checkout', tmp_path/'production'), (box/'checkout', box/'local/BeasiswaDesktop/../existing')]:
        with pytest.raises(q.Rejected):
            q.disposable(root, state, box)
