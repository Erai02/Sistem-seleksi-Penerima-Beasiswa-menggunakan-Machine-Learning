"""Desktop boundaries; only generated data and disposable local directories."""
import os
import sqlite3
from importlib.util import find_spec
from pathlib import Path

import pytest


def desktop():
    assert find_spec('scripts.desktop'), 'Desktop helper not installed'
    from scripts import desktop
    return desktop


def test_installation_scope(tmp_path, monkeypatch):
    d = desktop()
    project = tmp_path / 'a project'; project.mkdir()
    other = tmp_path / 'other project'; other.mkdir()
    monkeypatch.delenv('BEASISWA_DATA_HOME', raising=False)
    monkeypatch.setenv('LOCALAPPDATA', str(tmp_path / 'local app data'))
    state = d.state_for(project)
    assert state == d.state_for(project) and state != d.state_for(other)
    assert state.is_dir() and not state.is_relative_to(project)
    monkeypatch.setenv('LOCALAPPDATA', str(project / 'do not create'))
    with pytest.raises(ValueError):
        d.state_for(project)
    assert not (project / 'do not create').exists()


def test_research_copy_once_preserves_accounts_and_results(tmp_path, monkeypatch):
    import hashlib
    d = desktop()
    assert hasattr(d, 'research_db')
    source = tmp_path / 'source.sqlite3'
    with sqlite3.connect(source) as conn:
        conn.executescript("create table user(id); insert into user values(1); create table result(id); insert into result values(7)")
    conn.close()
    initial = source.read_bytes()
    monkeypatch.setattr(d, 'SOURCE_DB_SHA256', hashlib.sha256(initial).hexdigest())
    private = tmp_path / 'private'; private.mkdir()
    target = d.research_db(source, private)
    with sqlite3.connect(target) as conn:
        assert target.read_bytes() == initial
        assert conn.execute('select count(*) from user').fetchone() == (1,)
        assert conn.execute('select id from result').fetchone() == (7,)
        conn.execute('insert into user values(2)')
    conn.close()
    assert d.research_db(source, private) == target and source.read_bytes() == initial
    with sqlite3.connect(target) as conn:
        assert conn.execute('select id from user order by id').fetchall() == [(1,), (2,)]
    conn.close()
    source.write_bytes(initial + b'changed')
    fresh = tmp_path / 'fresh'; fresh.mkdir()
    with pytest.raises(ValueError):
        d.research_db(source, fresh)
    assert not (fresh / 'research').exists()


def test_research_rejects_linked_sidecar(tmp_path):
    d = desktop(); assert hasattr(d, 'database_path')
    other = tmp_path / 'original'; other.write_bytes(b'keep me')
    target = tmp_path / 'web.sqlite3'; target.touch()
    os.link(other, tmp_path / 'web.sqlite3-wal')
    with pytest.raises(ValueError):
        d.database_path(tmp_path)
    assert other.read_bytes() == b'keep me'


def test_demo_persists_accounts_and_synthetic_archive(tmp_path):
    d = desktop(); assert hasattr(d, 'loopback_site')
    from app.store import db, User, matrix, run_model
    def inspect(site, fresh):
        assert site.config['LOCAL_ACCOUNT_MODE'] and site.config['INDIVIDUAL_ENABLED']
        assert Path(site.config['INDIVIDUAL_DIR']).is_relative_to(tmp_path / 'latihan-v2')
        with site.app_context():
            codes, _ = matrix(); assert len(codes) == 64 and all(x.startswith('DEMO') for x in codes)
            assert run_model().query.count() == 1
            assert User.query.count() == (0 if fresh else 1)
            if fresh:
                user = User()
                user.username, user.role, user.password_hash = 'local-fixture', 'admin', 'not-a-password'
                db.session.add(user); db.session.commit()
            db.session.remove(); db.engine.dispose()
    inspect(d.synthetic_site(tmp_path), True)
    inspect(d.synthetic_site(tmp_path), False)
    assert not (tmp_path / 'research').exists()


def test_research_permission_bound_to_installation(tmp_path, monkeypatch):
    d = desktop(); assert hasattr(d, 'individual_allowed')
    state = tmp_path / 'install-A'; state.mkdir()
    monkeypatch.delenv('BEASISWA_INDIVIDUAL_INSTALL', raising=False)
    assert not d.individual_allowed(state)
    monkeypatch.setenv('BEASISWA_INDIVIDUAL_INSTALL', '1')
    assert not d.individual_allowed(state)
    monkeypatch.setenv('BEASISWA_INDIVIDUAL_INSTALL', state.name)
    assert d.individual_allowed(state) and not d.individual_allowed(tmp_path / 'install-B')


def test_browser_only_after_own_entry_page_responds():
    from flask import Flask
    d = desktop(); assert hasattr(d, 'serve')
    app = Flask(__name__)
    urls = []
    with pytest.raises(RuntimeError):
        d.serve(app, '/setup', opener=urls.append, once=True)
    assert urls == []
    good = Flask(__name__)
    good.add_url_rule('/setup', view_func=lambda: 'ready')
    d.serve(good, '/setup', opener=urls.append, once=True)
    assert len(urls) == 1 and urls[0].startswith('http://127.0.0.1:') and urls[0].endswith('/setup')


def test_setup_accepts_absent_research_but_rejects_partial(tmp_path, monkeypatch):
    d = desktop(); assert hasattr(d, 'check_research')
    monkeypatch.setattr(d, 'ROOT', tmp_path)
    assert d.check_research() is False
    (tmp_path / 'instance/validasi-berikut').mkdir(parents=True)
    with pytest.raises((ValueError, OSError)):
        d.check_research()

def test_profile_in_git_uses_sibling_storage(tmp_path, monkeypatch):
    d = desktop()
    profile = tmp_path / 'profile'
    (profile / '.git').mkdir(parents=True)
    project = tmp_path / 'source'
    project.mkdir()
    monkeypatch.delenv('BEASISWA_DATA_HOME', raising=False)
    monkeypatch.setenv('LOCALAPPDATA', str(profile / 'AppData'))
    state = d.state_for(project)
    assert state.parent == tmp_path / 'BeasiswaDesktop'
    monkeypatch.setenv('BEASISWA_DATA_HOME', str(profile))
    with pytest.raises(ValueError):
        d.state_for(project)


def test_login_survives_opening_another_local_server(tmp_path):
    import re
    import secrets
    from http.cookiejar import CookieJar
    from urllib.parse import urlencode, urlsplit
    from urllib.request import build_opener, HTTPCookieProcessor, ProxyHandler
    from app.relational import initialize
    from app.store import db

    d = desktop()
    browser = build_opener(ProxyHandler({}), HTTPCookieProcessor(CookieJar()))
    password = secrets.token_urlsafe(20)

    def page(url, data=None):
        with browser.open(url, data, timeout=10) as response:
            return response.url, response.read().decode()

    def form(html):
        token = re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
        return urlencode(dict(csrf_token=token, username='fixture', password=password,
                               confirm_password=password)).encode()

    def second_server(url):
        page(url)

    def first_server(url):
        canonical, html = page(url.replace('127.0.0.1', 'localhost'))
        assert canonical == url
        login, html = page(url, form(html))
        assert urlsplit(login).path == '/login'
        d.serve(other, '/login', opener=second_server, once=True)
        dashboard, _ = page(login, form(html))
        assert urlsplit(dashboard).path == '/dashboard'
        assert urlsplit(page(dashboard)[0]).path == '/dashboard'

    (tmp_path / 'first').mkdir()
    (tmp_path / 'other').mkdir()
    first = d.demo_at(tmp_path / 'first')
    other = d.demo_at(tmp_path / 'other')
    for site in (first, other):
        with site.app_context():
            initialize()
    try:
        d.serve(first, '/setup', opener=first_server, once=True)
    finally:
        for site in (first, other):
            with site.app_context():
                db.session.remove()
                db.engine.dispose()


@pytest.mark.parametrize('mode', ['research', 'demo'])
def test_both_launchers_require_research_without_demo_fallback(tmp_path, monkeypatch, mode):
    d = desktop()
    project = tmp_path / 'project'
    project.mkdir()
    monkeypatch.setattr(d, 'ROOT', project)
    state = tmp_path / 'state'
    state.mkdir()
    with pytest.raises(FileNotFoundError):
        d.loopback_site(mode, state)
    assert not (state / 'latihan-v2').exists()
