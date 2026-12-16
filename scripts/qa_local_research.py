"""Same-host Windows acceptance, not a distribution/export utility.

Run from the authorized checkout with its locked CPython 3.13.15 venv:
  python -B -m scripts.qa_local_research --same-host
  python -B -m scripts.qa_local_research --same-host --fresh-only --wheel-cache <verified-wheel-dir>
--current-only uses the real profile and only login/read pages; never visits /individual.
--fresh-only builds an external literal source allowlist, fresh profile + real app venv,
then exercises no-payload rejection, synthetic demo and genuine privately staged research.
Optional wheel cache supplies locked dependencies only; no inherited DB, account or venv.
No screenshot, URL, cookie, password, HTML, raw worksheet or private path in output.
Results are HTTP acceptance, not a browser UI or student UAT. No Git operations.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from hashlib import file_digest, sha256
from http.cookiejar import CookieJar
from html.parser import HTMLParser
import json
import logging
import os
from pathlib import Path
from queue import Empty, Queue
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from threading import Thread
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import (build_opener, HTTPCookieProcessor, HTTPRedirectHandler,
                            ProxyHandler, Request)

ROOT = Path(__file__).absolute().parents[1]
CODE = tuple("""app/__init__.py
app/accounts.py
app/commands.py
app/individual.py
app/intake.py
app/manage.py
app/modelio.py
app/relational.py
app/relational_site.py
app/research_site.py
app/research_summary.py
app/security.py
app/static/accounts.js
app/static/radar.js
app/static/site.css
app/static/site.js
app/static/vendor/bootstrap-LICENSE.txt
app/static/vendor/bootstrap.min.css
app/store.py
app/templates/_desktop_mode.html
app/templates/accounts/admin_form.html
app/templates/accounts/fields.html
app/templates/accounts/list.html
app/templates/accounts/profile.html
app/templates/accounts/setup.html
app/templates/base.html
app/templates/dashboard.html
app/templates/error.html
app/templates/evaluation.html
app/templates/home.html
app/templates/individual.html
app/templates/individual_download.html
app/templates/individual_result.html
app/templates/individual_sheet.html
app/templates/login.html
app/templates/manage_delete.html
app/templates/manage_form.html
app/templates/manage_index.html
app/templates/manage_list.html
app/templates/prediction.html
app/templates/wp.html
app/views.py
ml/__init__.py
ml/engine.py
ml/individual.py
ml/individual_store.py
ml/research.py
ml/validasi_lanjutan.py
package-lock.json
package.json
requirements-win-py313.lock
requirements.txt
scripts/account_backup.py
scripts/desktop.py
scripts/desktop_accounts.py
scripts/desktop_runtime.py
scripts/npm-launcher.cjs
scripts/portabilitas.py
scripts/portabilitas_riset.py
scripts/private_files.py
scripts/research_bootstrap.py
scripts/research_payload.py
scripts/runtime-standalone.cjs""".split())
PACKAGE = ('active', 'group.joblib', 'metrics.json', 'validation.json', 'work-seed.sqlite3')
MODELS = ('MLPClassifier', 'DecisionTreeClassifier')
# tests/test_individual_research_optin.py + scripts/qa_portable_e2e.py (aggregate only).
CASES = {'0088': ('70:30', 77, 33, 5.614985989, 1.944069882, 31, 29),
         '0080': ('70:30', 77, 33, 6.076365553, 2.057071685, 33, 33),
         '0083': ('80:20', 88, 22, 5.839389536, 2.025612971, 21, 20),
         '0153': ('80:20', 88, 22, 5.099123945, 1.795616238, 20, 18)}


class Rejected(Exception):
    """Literal diagnostic only. Never pass an exception, path or body here."""


def need(ok, message):
    if not ok:
        raise Rejected(message)


def safe(p):
    from scripts.desktop import local
    return local(p)


def stage(root, dest):
    safe(root); safe(dest)
    need(not dest.is_relative_to(root) and not any((p/'.git').exists() for p in (dest, *dest.parents)),
         'stage_must_be_external')
    dest.mkdir(mode=0o700)  # must not exist
    for name in CODE:
        src = safe(root/name)
        need(stat.S_ISREG(src.stat().st_mode) and src.stat().st_size <= 4*1024*1024, 'invalid_source_member')
        data = src.read_bytes(); data.decode('utf-8-sig')
        target = dest/name; target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as f:
            f.write(data)


def announced(line):
    m = re.fullmatch(r'Situs lokal: http://127\.0\.0\.1:([1-9][0-9]{0,4})/login \(Ctrl\+C untuk berhenti\)\.', line)
    if m and int(m[1]) <= 65535:
        return int(m[1])
    return None


def disposable(project, state, box):
    need(project == box/'checkout' and project != ROOT and box.is_absolute() and
         state.parent == box/'local/BeasiswaDesktop' and state.name not in ('', '.', '..') and
         not any('..' in p.parts or p.resolve() != p or (p/'.git').exists()
                 for p in (project, state, box, *box.parents)), 'not_disposable')
    safe(project); safe(state); safe(box)


def env_for(box, fresh):
    keys = 'SYSTEMROOT SYSTEMDRIVE WINDIR COMSPEC PROGRAMFILES PROGRAMFILES(X86) PROGRAMW6432 PATHEXT NUMBER_OF_PROCESSORS PROCESSOR_ARCHITECTURE'
    env = {k:os.environ[k] for k in keys.split() if k in os.environ}
    for k, sub in [('LOCALAPPDATA','local'), ('APPDATA','roaming'), ('USERPROFILE','profile')]:
        env[k] = str(box/sub) if fresh else os.environ[k]
        if fresh:
            (box/sub).mkdir(mode=0o700)
    tmp = box/'tmp'; tmp.mkdir(mode=0o700, exist_ok=True)
    node = Path(os.environ['ProgramFiles'])/'nodejs'
    need((node/'node.exe').is_file() and (node/'node_modules/npm/bin/npm-cli.js').is_file(), 'npm_missing')
    env.update(HOME=env['USERPROFILE'], TEMP=str(tmp), TMP=str(tmp), TMPDIR=str(tmp),
               PATH=os.pathsep.join(map(str, (node, Path(sys.base_prefix), Path(env['SYSTEMROOT'])/'System32'))),
               NPM_CONFIG_USERCONFIG=os.devnull, NPM_CONFIG_GLOBALCONFIG=str(box/'no-global-npmrc'),
               NPM_CONFIG_CACHE=str(box/'npm-cache'), NPM_CONFIG_LOGS_MAX='0', NPM_CONFIG_AUDIT='false',
               NPM_CONFIG_UPDATE_NOTIFIER='false', BEASISWA_NO_BROWSER='1', PYTHONDONTWRITEBYTECODE='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONIOENCODING='utf-8')
    return env, node


@contextmanager
def launch(project, cfg, mode, *, missing=False):
    env, node = cfg
    # Invoke npm's actual CLI/lifecycle. No mocked dispatch, stdin, persistent logs or browser handoff.
    p = subprocess.Popen([node/'node.exe', node/'node_modules/npm/bin/npm-cli.js','run',mode],
                         cwd=project, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
    events = Queue()

    def drain():
        try:
            for raw in p.stdout:
                line = raw.decode('utf-8', 'replace').strip(); port = announced(line)
                if port:
                    events.put(('port', port))
                if ('Artefak riset belum lengkap' in line or 'Payload riset tidak lengkap' in line
                        or 'research-private' in line and ('belum lengkap' in line or 'tidak lengkap' in line)):
                    events.put(('missing', None))
                if (line.startswith('Ditolak:') or 'Gagal:' in line):
                    events.put(('rejected', None))
        finally:
            events.put(('exit', None))
    reader = Thread(target=drain, daemon=True); reader.start()
    from time import monotonic
    deadline = monotonic() + 1200
    try:
        reason_seen = False
        while True:
            try:
                event, port = events.get(timeout=max(0, deadline-monotonic()))
            except Empty:
                raise Rejected('npm_timeout') from None
            if event == 'port':
                need(not missing, 'missing_package_started_server'); break
            if event == 'missing':
                reason_seen = True
            if event == 'exit':
                need(missing and reason_seen and p.wait(timeout=5) == 2, 'unexpected_npm_exit'); break
        yield port
    finally:
        if p.poll() is None:
            # taskkill can race a server's natural exit; never hide the assertion that
            # caused teardown. Parent termination is an explicit second attempt.
            subprocess.run([Path(env['SYSTEMROOT'])/'System32/taskkill.exe','/PID',str(p.pid),'/T','/F'],
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           check=False, timeout=30)
        try:
            p.wait(timeout=10)
        except subprocess.TimeoutExpired:
            p.kill(); p.wait(timeout=10)
        reader.join(timeout=10); p.stdout.close()
        need(not reader.is_alive(), 'launcher_tree_not_closed')


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


class Web:
    def __init__(self, port):
        self.origin = f'http://127.0.0.1:{port}'
        self.opener = build_opener(ProxyHandler({}), NoRedirect(), HTTPCookieProcessor(CookieJar()))

    def request(self, path, status=200, fields=None):
        need(re.fullmatch(r'/[a-zA-Z0-9/-]*',path) and not path.startswith('//'), 'unsafe_request_target')
        req = Request(self.origin+path, None if fields is None else urlencode(fields).encode('ascii'),
                      headers={'Origin': self.origin})
        try:
            result = self.opener.open(req, timeout=90)
        except HTTPError as e:
            result = e
        with result:
            need(result.status == status, 'http_expected_'+str(status)+'_got_'+str(result.status))
            body = result.read(2**20+1); need(len(body)<=2**20, 'unexpected_body_size')
            return body.decode('utf-8'), result.headers.get('Location')

    def post(self, path, fields, status):
        html,_ = self.request(path)
        token = re.search(r'name="csrf_token" value="([^"]{1,256})"', html)
        need(token, 'csrf_form_missing')
        return self.request(path, status, {**fields, 'csrf_token':token[1]})[1]


class Tables(HTMLParser):
    """Extract rendered table cells and text, in memory; never serialize this object."""
    def __init__(self, body):
        super().__init__(convert_charrefs=True)
        self.tables = []; self.classes = []; self.text = []; self.row = self.cell = None
        self.feed(body); self.close()

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.tables.append([]); self.classes.append(dict(attrs).get('class','').split())
        elif tag == 'tr':
            self.row = []; self.tables[-1].append(self.row)
        elif tag in ('td','th'):
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ('td','th') and self.cell is not None:
            self.row.append(' '.join(''.join(self.cell).split())); self.cell = None
        elif tag == 'tr':
            self.row = None

    def handle_data(self, data):
        if data.strip():
            self.text.append(data.strip())
        if self.cell is not None:
            self.cell.append(data)


def evaluation(body, genuine):
    doc = Tables(body); matrices = [rows for cls,rows in zip(doc.classes,doc.tables) if 'cm' in cls]
    need(len(matrices)==(6 if genuine else 4), 'evaluation_card_count')
    need('Model aktif:' in body and all(k in body for k in MODELS), 'model_status')
    if genuine:
        expected = [[[17,2],[1,13]], [[17,2],[0,14]], [[11,2],[1,8]], [[11,2],[0,9]], [[1,2],[2,5]], [[0,3],[2,5]]]
        actual = [[[int(v) for v in row[1:]] for row in matrix[1:]] for matrix in matrices]
        need(sorted(actual[:2])==sorted(expected[:2]) and sorted(actual[2:4])==sorted(expected[2:4])
             and actual[4:]==expected[4:], 'group_or_validation_confusion_matrix')
        need(all(x in body for x in ('77 data latih · 33 data uji','88 data latih · 22 data uji',
             'WP: 6/10 sesuai. Model tambahan: 5/10 sesuai.', 'Minimum 10 data terpenuhi')), 'validation_totals')


def login(port, name, role, genuine):
    web = Web(port)
    need(web.request('/dashboard',302)[1]=='/login', 'anonymous_dashboard')
    need(web.post('/login',dict(username=name,password=name),302)=='/dashboard', 'login_redirect')
    body,_ = web.request('/dashboard')
    n = 110 if genuine else 64
    need(all(k in body for k in ('RUANG KERJA / '+role.upper(), f'Alternatif valid: {n} ',
             'MODE PENELITIAN — 110 ALTERNATIF' if genuine else 'MODE LATIHAN — DATA SINTETIS',
             '>Siap</span>', 'href="/individual"')), 'wrong_dashboard')
    m = re.search(r'<div class="metrics">(.*?)<div class="split',body,re.S)
    vals = list(map(int,re.findall(r'<strong>([0-9]+)</strong>',m[1]))) if m else []
    need(vals==[n,5,5*n,1], 'dashboard_counts')
    access = 200 if role=='admin' else 403
    web.request('/manage/users',access); ev,_ = web.request('/evaluasi',access)
    if access==200:
        evaluation(ev,genuine)
    return web


def reference(dbfile):
    # Same read-only web cohort projection as tests/test_individual_research_optin.py.
    # Only Individual experiments train, and only in memory (never publish models).
    from app import create_app
    from app.individual import cohort
    from app.store import db
    from ml.individual import experiment
    site = create_app(dict(SCHEMA_RELATIONAL=True, SQLALCHEMY_DATABASE_URI=
                      'sqlite:///'+dbfile.as_uri()+'?mode=ro&uri=true',
                      SQLALCHEMY_ENGINE_OPTIONS={'hide_parameters':True}))
    with site.app_context():
        try:
            cols, records = cohort()
        finally:
            db.session.remove(); db.engine.dispose()
        need([k for k,_ in sorted(records)[:3]]==['A001','A003','A004'], 'reference_cohort')
        result = {}
        for digits, (split,tr,te,total,median,mlp,dt) in CASES.items():
            sheet, agg = experiment(digits,cols,records); prof = sheet['profile']
            need(prof['seed']==int(digits[-3:]) and prof['weights']==
                 [*(int(k)+1 for k in digits),int(digits[-2:])%5+1], 'reference_profile')
            need(abs(sheet['sum_s']-total)<=0.51e-9 and abs(agg['threshold']-median)<=0.51e-9,
                 'reference_wp_or_threshold')
            need((agg['split'],agg['n_train'],agg['n_test'],agg['n_valid'],agg['n_excluded'])==
                 (split,tr,te,110,0) and set(agg['models'])==set(MODELS), 'reference_split')
            for model,wins in zip(MODELS,(mlp,dt)):
                metrics = agg['models'][model]; cm = metrics['confusion_matrix']
                need(sum(row['support'] for row in metrics['per_class'].values())==te and
                     cm[0][0]+cm[1][1]==wins and abs(metrics['accuracy']-wins/te)<1e-12, 'reference_metrics')
                if digits=='0088':
                    need(cm==([[14,2],[0,17]] if model==MODELS[0] else [[15,1],[3,14]]), 'reference_0088')
            # Compare every displayed WP field including factors, powers, S, V and ranks.
            html = site.jinja_env.get_template('individual_sheet.html').render(sheet=sheet).strip()
            result[digits] = (html,agg)
    return result


def individual(web, digits, ref):
    path = web.post('/individual',{'digits':digits},303)
    need(path and re.fullmatch(r'/individual/[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}',path), 'result_redirect')
    body,_ = web.request(path); sheet,_ = web.request(path+'/lembar')
    aggregate,_ = web.request(path+'/agregat')
    expected, metrics = ref
    need(('Hasil individual · '+digits) in body and expected in body and expected in sheet, 'web_wp_mismatch')
    need(json.loads(aggregate)==metrics, 'web_full_aggregate_mismatch')
    return path


def stamp(path):
    path = safe(path)
    if not path.exists():
        return None
    st = path.stat(); need(stat.S_ISREG(st.st_mode), 'not_regular')
    with path.open('rb') as f:
        return (st.st_mtime_ns, file_digest(f,'sha256').digest())


def source_stamps(project):
    # Literal paths only; never enumerate or read account state, data/, or private/.
    from scripts.research_payload import load
    try:
        files = load(project)
    except FileNotFoundError:
        # An absent verified payload is a negative case, not permission to infer
        # from another checkout. Record only known package/snapshot file metadata.
        names = ['research-private/'+k for k in PACKAGE]
        names += ['instance/research-v2/'+k for k in ('web.sqlite3','migration.json','summary.json','models/active')]
        names += ['instance/validasi-berikut/summary.json','instance/validasi-berikut/provenance.json']
        return {'payload':'absent', **{k:stamp(project/k) for k in names}}
    run = files['active'].decode('ascii')
    need(set(files)==set(PACKAGE) and re.fullmatch('[0-9a-f]{32}',run), 'unexpected_package')
    names = ['research-private/'+k for k in PACKAGE]
    if not (project/'research-private').exists():
        names += ['instance/research-v2/'+k for k in ('web.sqlite3','migration.json','summary.json','models/active',
                  f'models/{run}/model.joblib',f'models/{run}/metrics.json')]
        names += ['instance/validasi-berikut/summary.json','instance/validasi-berikut/provenance.json']
    return {'payload':'verified', **{k:stamp(project/k) for k in names}}


def work_stamps(state, key):
    work = safe(state/key); names = ['desktop-ready','web.sqlite3','individual/individual.sqlite3']
    for f in ('web.sqlite3','individual/individual.sqlite3'):
        for suffix in ('-journal','-wal','-shm'):
            need(not safe(work/(f+suffix)).exists(), 'live_db_cannot_compare')
    if (work/'models').exists():
        need(key=='latihan-v2', 'unexpected_research_model_publication')
        run = safe(work/'models/active').read_text('ascii').strip()
        need(re.fullmatch('[0-9a-f]{32}',run), 'invalid_demo_model')
        names += ['models/active',f'models/{run}/model.joblib',f'models/{run}/metrics.json']
    return {k:stamp(work/k) for k in names}


def warm_wheels(source, state):
    lock = safe(ROOT/'requirements-win-py313.lock'); data = lock.read_bytes()
    target = safe(state/('wheels-'+sha256(data).hexdigest())); target.mkdir(parents=True)
    for line in data.decode('ascii').splitlines():
        if not line or line.startswith('#'):
            continue
        name,ver,digest = re.fullmatch(r'([\w.-]+)==([\w.!+-]+) --hash=sha256:([0-9a-f]{64})',line).groups()
        pattern = re.sub('[-_.]+','_',name)+'-'+ver+'-*.whl'
        wheels = list(safe(source).glob(pattern)); need(len(wheels)==1,'wheel_cache_incomplete')
        wheel = safe(wheels[0]); need(stamp(wheel)[1].hex()==digest,'wheel_cache_digest')
        shutil.copyfile(wheel,target/wheel.name)


def note(report, stage, **result):
    report['stage'] = stage; report['checks'].update(result)
    print(json.dumps({'stage':stage,**result}),flush=True)


def exercise(report, project, cfg, state, mode, box=None):
    fresh = box is not None
    if fresh:
        disposable(project,state,box)
    genuine = mode=='dev'; key = 'research' if genuine else 'latihan-v2'
    label = ('fresh_' if fresh else 'current_')+mode
    note(report,label+'_startup')
    with launch(project,cfg,mode) as port:
        admin = login(port,'admin','admin',genuine); assessor = login(port,'user','penilai',genuine)
        note(report,label+'_http', **{label:{'logins':2,'penilai_admin_routes':[403,403],
             'counts':([110,5,550] if genuine else [64,5,320]),'evaluations':4,'validation_n':10 if genuine else None}})
        if fresh and genuine:
            disposable(project,state,box)
            refs = reference(safe(state/'research/web.sqlite3')); ids = []
            for i,digits in enumerate(CASES):
                web = admin if i<2 else assessor
                note(report,label+'_individual_'+digits)
                path = individual(web,digits,refs[digits]); ids.append(path)
                other = assessor if web is admin else admin
                for suffix in ('','/agregat','/lembar'):
                    other.request(path+suffix,404)
            note(report,label+'_individuals_verified', individual_cases=list(CASES), cross_account_denials=12)
    before = work_stamps(state,key)
    need(before['web.sqlite3'] is not None,'missing_work')
    if fresh and genuine:
        need(before['individual/individual.sqlite3'] is not None,'missing_archive')
    with launch(project,cfg,mode) as port:
        login(port,'admin','admin',genuine)
        if fresh and genuine:
            owner = login(port,'user','penilai',True)
            need(json.loads(owner.request(ids[-1]+'/agregat')[0])==refs['0153'][1], 'restart_archive_not_readable')
    need(before==work_stamps(state,key),'restart_changed_work_or_models')
    note(report,label+'_restart', **{label+'_stable':True})


def state_at(project, cfg):
    from scripts.desktop import state_for
    from unittest.mock import patch
    with patch.dict(os.environ, LOCALAPPDATA=cfg[0]['LOCALAPPDATA']):
        return state_for(project, create=False)


def fresh_run(report, box, cache):
    from scripts.private_files import private_acl
    from scripts.research_payload import load
    project = box/'checkout'; stage(ROOT,project)
    cfg = env_for(box,True); state = state_at(project,cfg); disposable(project,state,box)
    need(not any((box/'local').iterdir()), 'profile_not_new')
    if cache:
        warm_wheels(cache,state)
    note(report,'fresh_negative', cached_wheels=bool(cache), code_only_files=len(CODE))
    with launch(project,cfg,'dev',missing=True):
        pass
    need(not (state/'research').exists() and not (state/'latihan-v2').exists(), 'fallback_created_work')
    note(report,'fresh_missing_verified', no_payload_no_server_or_work=True)
    exercise(report,project,cfg,state,'demo',box)
    note(report,'fresh_private_package')
    # Only publish the already verified same-host projection under this ACL-checked disposable tree.
    data = load(ROOT); need(set(data)==set(PACKAGE), 'unexpected_package')
    folder = safe(project/'research-private'); folder.mkdir(mode=0o700); private_acl(folder)
    for k in PACKAGE:
        with (folder/k).open('xb') as f:
            f.write(data[k])
    refs = source_stamps(project)
    exercise(report,project,cfg,state,'dev',box)
    need(source_stamps(project)==refs, 'staged_package_changed')
    actual = {p.relative_to(project).as_posix() for p in project.rglob('*') if p.is_file()}
    need(actual==set(CODE)|{'research-private/'+k for k in PACKAGE},'unexpected_checkout_artifacts')
    note(report,'fresh_complete', package_stable=True, no_group_model_published=True)


def main(args=None):
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('--same-host',required=True,action='store_true')
    pick=ap.add_mutually_exclusive_group(); pick.add_argument('--current-only',action='store_true'); pick.add_argument('--fresh-only',action='store_true')
    ap.add_argument('--wheel-cache', type=Path, help='Fresh profile only. Copy dependency wheels after lock verification.')
    ap.add_argument('--private-parent', type=Path, help='Existing private local non-repository directory for disposable QA.')
    opt = ap.parse_args(args)
    report = {'stage':'preflight','checks':{},'ok':False,'cleanup':False}
    box=None; logging.disable(logging.CRITICAL)
    try:
        need(os.name=='nt' and sys.version_info[:3]==(3,13,15),'need_locked_windows_venv')
        from scripts.private_files import private_acl
        parent = safe(opt.private_parent or Path(os.environ['LOCALAPPDATA'])/'BeasiswaDesktop')
        need(parent.is_dir() and not parent.is_relative_to(ROOT) and not any((p/'.git').exists() for p in (parent,*parent.parents)),
             'need_external_private_parent')
        box = Path(tempfile.mkdtemp(dir=parent, prefix='qa-local-')); private_acl(box)
        note(report,'source_baseline'); baseline = source_stamps(ROOT)
        if not opt.current_only:
            fresh_run(report,box,opt.wheel_cache)
        if not opt.fresh_only:
            cfg = env_for(box,False); state = state_at(ROOT,cfg)
            exercise(report,ROOT,cfg,state,'dev'); exercise(report,ROOT,cfg,state,'demo')
        need(baseline==source_stamps(ROOT), 'source_snapshot_changed')
        note(report,'complete',source_snapshot_stable=True)
        report['ok'] = True
    except Exception as exc:
        report['error'] = str(exc) if isinstance(exc,Rejected) else type(exc).__name__
        import traceback
        report['harness_line'] = [f.lineno for f in traceback.extract_tb(exc.__traceback__) if Path(f.filename)==Path(__file__)][-1:]
    finally:
        if box is not None:
            try:
                shutil.rmtree(box)
            except OSError:
                pass
        report['cleanup'] = box is None or not box.exists()
        report['ok'] = report['ok'] and report['cleanup']
        print(json.dumps(report),flush=True)
    return 0 if report['ok'] else 1


if __name__=='__main__':
    raise SystemExit(main())
