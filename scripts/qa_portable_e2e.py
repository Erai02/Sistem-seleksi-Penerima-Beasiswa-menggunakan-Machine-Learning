"""Local-only Windows acceptance test. Run with --same-host-qa from Playwright 1.66.0
on CPython 3.13.15. Never distribute provision, browser profile, worksheets or WORK.
The npm process has its own environment, empty LOCALAPPDATA and fresh working tree.
Only source on the reviewed byte manifest may enter it. Update hashes after review,
not to silence drift. Only the aggregate report + source fingerprints survive cleanup.
"""
import hashlib
import json
import os
from contextlib import closing, contextmanager
from importlib.metadata import version
from pathlib import Path
import re
import secrets
import shutil
import sqlite3
import stat
import subprocess as sp
import sys
import tempfile
import time
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = Path.home() / 'AppData/Local/hermes/cache/scratch'
PINS = {name: sha for sha, name in (line.split(' ', 1) for line in """01175a5d35bd7083a037089813280688c332a16cafae5ca0186f10e0d81ea396 app/__init__.py
ceb77d75d445e894b4d2550a8084777948f26d92f3aafd2493d6b4817cca3db4 app/accounts.py
bcecd1d0431edbe60cbda7cecb9cb7a1b35acf20853edb3d6b848681c56b6502 app/commands.py
89827e164193401b7a28e001f29debc6c72f2df05b0742aa076dc4ee3487790a app/individual.py
cab65edc7ecaf5df6e3932b8a4fb51146434234ae62327b41cce21f29671b0f4 app/intake.py
e1b7aff24f5b7984b96c88a590f2f015df2eeab97acd64227b6b4e480f6b4b99 app/manage.py
983f0b3f4ddd975b2cf57bd1d7d4513b8011e7e4c337aaa753e3771857e6d18d app/modelio.py
ac414e871e43d874f20ce79ddd052f6652e7e5f7374b4bb6224364a527c85c53 app/relational.py
9b01fa4a63948ac980531f214313a76202dca85d4f77f621d5850ac42d708ca7 app/relational_site.py
9c084c8479cb5ef105116d0cbafff2224637878553ee4eaac49d80f07ec58cb0 app/research_site.py
bcfd952551516db70aeb2a54e33478616f82d1d7a77925e19e4a3d239a47fe02 app/research_summary.py
2d32469a636221c27969985c6fc33d134292cd023fc2c3c42d910928f2a1e573 app/security.py
723caf959ac380ab622766373b62d76d1e66350a5d507714e74e7000184d328d app/static/accounts.js
9bfca3a2f3b05970641245a9e5ea277c5325c97fe1f99b5b591d11a39def61d8 app/static/radar.js
e8ff3ca4bf750beb2b8b8187046ccf6e954f53b02ad665eb4a64d424d4524fa5 app/static/site.css
192599fc94fbb4f011d9c8bd001be52f5f5c61b123adc5c4efebd45ed24f2ddc app/static/site.js
493e9d585759d93207d24c5060c77ec30b0ee0b9a1ee25e5bd3b6c77cc5846bd app/static/vendor/bootstrap-LICENSE.txt
b0a21045f42b8884ae43d97fe386f5cc77d09e21972611a89d5b41d8b952b88b app/static/vendor/bootstrap.min.css
d242eb6ddfb51a890ce8d37c298439fe515f2abeacbca3c7b4baae714cb1e17e app/store.py
735a9631a6df10808bec02083f3dcc1b0a22a9b9a81717e98de147e9efa14e55 app/templates/_desktop_mode.html
e125c478f015e5891c713d684c48a6629f9205dc6ff3a223655d5e90ced795fa app/templates/accounts/admin_form.html
8f2762f329762c4fec864717ba2564a80c1714a96b3b579a31a0968bd5399081 app/templates/accounts/fields.html
cbd31058df22b9dea35b30ba8f83cd2820c80731300602ed5d96192367cfd578 app/templates/accounts/list.html
5089691866f7df98ac835ee33f46f0be9c4eb5740de656d9fb8ae0632753f743 app/templates/accounts/profile.html
e08f4b1cada3660208e86badc40eb0600fbbf4f6c257f08e4c017e620643297b app/templates/accounts/setup.html
46f5f3bc606cf9869cf9d0f5048392be266b1b0ed18f14844048913caf7129e5 app/templates/base.html
fd6b83dd2f1a666ebf3d7030a7fb1e02954a29c2f1f9ec897a8183cdb62821ec app/templates/dashboard.html
7bd1fdc42c61281783de15f78086021ff4951e47013bbba722dd1b8fdbdc3405 app/templates/error.html
f39ff25645fedd56e17f42c154343d28cdb4cabcad20c57d346ff83c0e05065f app/templates/evaluation.html
1b0d196e8e150d24a88bf88589060b60de4718785cb3b86f712f30efa8736f59 app/templates/home.html
80d63a2dc4cdf07ddd927d2fae117d90a109408eb19bdbbef4ce11cc61064ac6 app/templates/individual.html
bacdfc028fe2fe0692cba58a81c3fd07d6be7dec249ab5e0f07e9602d82015fb app/templates/individual_download.html
176667acc23b699b9648b75dc587300a144bec0f46ae58a27a3ffeabe9b4fcd5 app/templates/individual_result.html
76bbcc4f7a985d0a37a8198b50b11c8baaba32b356f26a0323b51d9622c5912b app/templates/individual_sheet.html
4d54e9bf017ed34070a0d544ebf4a2ac0400bf574ae91299216332bfbc07a718 app/templates/login.html
d4c183ba8e4ba8a7ca7765df6a298223696ab796d0268d5bed3226d5241a9338 app/templates/manage_delete.html
9cd6f243dcbeaabcb85f59ef0b473f028aaca9b346900c23f834875ce75d3ecd app/templates/manage_form.html
135306c7d7d56c9a48f1e34ca8777995e23950a6f8df614ad6676b03070d4da4 app/templates/manage_index.html
78a756fb2eb1e51fc8746f52affba65589eb0891d41fe4b236f09ee671bad399 app/templates/manage_list.html
1f7bf84e59fca9992c39701718cf9aeff2c5c3c3dbf64ef7499939c8866345bd app/templates/prediction.html
0226c322fd880be054a3038afc7bc2092f3ebe44caf0fde7c9e06e867b4756c8 app/templates/wp.html
dfed77fa6295ae4692f978448c0269523dc9a43ab2d805e8aff3aaff69884150 app/views.py
27e1e46e4690ed9ad32495ca40aa2f3723871b8c6bc0f09cc82b95760ea9a0e3 ml/__init__.py
5c20b8d406fc9e36b4ec49d556006e231514c4f97db056f69949abcb8b4f0dae ml/engine.py
3b3dbfc8729d306d68a05b14c09ac321fe005c354d19d3b1993c194085d401a9 ml/individual.py
3d59c90fda818ec660e1cc18895d4f8c8ef601185888f46f13ab68df207a386c ml/individual_store.py
152f6669d0ca47bd42e6bcd68c81a16da4ce24a8f2da68a19448b7e8e4a23667 ml/research.py
954d9911ab9f503629759eac20db3fc4dcc3f1059f9deb886458f27a8d5e6a27 ml/validasi_lanjutan.py
ee8f50ece9fe7d789b66d7be318fd91e3ce761217d56765c4e11ebc8dd0554b9 package-lock.json
a64af102355f564fd43acf6dac1e8b3aa32bf22e64ac9fb68468a7d036314f04 package.json
112037a7eab9eca9babea1e7af8a1bc4e992235f623392a42a2e1c186e09523f requirements-win-py313.lock
5f8e8b1bf5bfb2873fc8d9e1654478f58cac40c60901960ae457de8b1abe4cdf requirements.txt
72c5b56515220d336fb6dd17bdd1ef433b10e0b84b35acf8a01efafee8a099ee scripts/account_backup.py
fe460b0e5cddb0c06976cbc1f40c3c07adaca076e7515a5f089a292cb217ae0a scripts/desktop.py
387a50e68f86fed7b6574d8b2f48399d346b116424176b21fbf3269dc7882427 scripts/desktop_accounts.py
98fd439008dcbfd69797f37faf2602d28cc26737986b0f14d987ed52a230aff5 scripts/desktop_browser.py
75cd930acccee0455bd39556806e282712e626f66853e341a3a0e7bb2e90cf56 scripts/desktop_runtime.py
23a3b930af81a9831e6716b5f5cc75c1318c2af11d1904d1cbc05aa5fb664ae9 scripts/npm-launcher.cjs
ba2b947013e9ff9f78b5c5c731ee2ae1fb6c085eb9c06df449f4865255a86097 scripts/portabilitas.py
5dd2f102caf16301b3bf7eb04c09d4b7c1e5fafc1c8541a3cd0d60fedd47e47c scripts/portabilitas_riset.py
549a921b47559b2eabb4fcd2dbf20339c72aa63b3c0b8720d799fc464b20c6df scripts/research_bootstrap.py
66196573571996edb1577ba4db538d0dc3a0f3cb37e48b8abf4ad850adfd006e scripts/research_grant.py
401fe373dabe2141381d8ada2508506562cb3b8fd21a014cbe191d9fb7fec58a scripts/research_owner.py
122076378ef9e74307ab31b847eea090cace858ffeb28f0b622bd71c2ee6c063 scripts/runtime-standalone.cjs""".splitlines())}
RESULT: dict = {'checks': {}, 'launches': [], 'individual': [], 'errors': []}
PHASE = 'preflight'


class CheckFailed(Exception):
    pass


def need(ok, code):
    if not ok:
        raise CheckFailed(code)


def phase(name):
    global PHASE
    PHASE = name
    print(json.dumps({'phase':name}),flush=True)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def local(p):
    for q in (*reversed(p.parents), p):
        st = q.lstat()
        need(not (st.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT) and
             (not q.is_file() or st.st_nlink == 1), 'redirected_path')
    return p


def stage(project):
    project.mkdir(mode=0o700)
    for name, expected in PINS.items():
        data = local(ROOT / name).read_bytes()
        need(digest(data) == expected, 'source_changed: ' + name)
        target = project / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as fd:
            fd.write(data)
    need(set(p.relative_to(project).as_posix() for p in project.rglob('*') if p.is_file()) == set(PINS), 'unexpected_stage_file')
    RESULT['source_manifest_sha256'] = digest(json.dumps(PINS, sort_keys=True).encode())
    RESULT['checks']['clean_stage_files'] = len(PINS)


def environment(box):
    keys = 'SYSTEMROOT WINDIR COMSPEC PATHEXT PROGRAMFILES PROGRAMFILES(X86) PROGRAMW6432 SYSTEMDRIVE NUMBER_OF_PROCESSORS PROCESSOR_ARCHITECTURE'.split()
    env = {k:os.environ[k] for k in keys if k in os.environ}
    for k, name in [('USERPROFILE','profile'),('APPDATA','roaming'),('LOCALAPPDATA','local'),('TEMP','tmp')]:
        path = box / name
        path.mkdir(mode=0o700)
        env[k] = str(path)
    env.update(TMP=env['TEMP'], TMPDIR=env['TEMP'], HOME=env['USERPROFILE'],
               PATH=os.pathsep.join(map(str,(Path(sys.base_prefix).resolve(strict=True), NODE.parent, Path(env['SYSTEMROOT'])/'System32'))),
               NPM_CONFIG_CACHE=str(box/'npm-cache'), NPM_CONFIG_USERCONFIG=os.devnull,
               NPM_CONFIG_UPDATE_NOTIFIER='false', NPM_CONFIG_AUDIT='false', NPM_CONFIG_FUND='false',
               NO_PROXY='127.0.0.1,localhost', PYTHONDONTWRITEBYTECODE='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
    return env


def kill_tree(p):
    if p.poll() is None:
        sp.run([Path(os.environ['SYSTEMROOT'])/'System32/taskkill.exe','/pid',str(p.pid),'/t','/f'],
               stdin=sp.DEVNULL, stdout=sp.DEVNULL, stderr=sp.DEVNULL, timeout=20)
        p.wait(timeout=10)


def npm(project, env, name, *, wait=True, expect=0, timeout=120):
    start=time.monotonic()
    p=sp.Popen([NODE, NPM, 'run', name],cwd=project,env=env,stdin=sp.DEVNULL,
               stdout=sp.PIPE if wait else sp.DEVNULL, stderr=sp.STDOUT, creationflags=sp.CREATE_NO_WINDOW)
    if not wait:
        return p
    try:
        buf=p.communicate(timeout=timeout)[0]
        rec={'npm': name, 'exit':p.returncode,'seconds':round(time.monotonic()-start,1)}
        # Never return raw child output. Match only known fixed diagnostics.
        for token in ['venv privat','CPython 3.13.15 x64 terverifikasi','provision cocok','Ditolak:',
                      'Venv belum siap','hash lock','sertifikat TLS','wheel tidak ditemukan','proxy','Gagal:','HTTP 403']:
            if token.encode() in buf: rec.setdefault('signals',[]).append(token)
        RESULT['launches'].append(rec)
        need(p.returncode==expect, 'unexpected_npm_exit')
        return buf
    finally:
        kill_tree(p)


# Runs inside the freshly installed app venv (not the tester). Trust is changed on
# disk in ONLY the checkummed staged module, before importing verifier/issuer.
OWNER = r"""
import sys, json, os, hashlib, traceback
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
p, source, box = map(Path,sys.argv[1:4]); expected=sys.argv[4]
assert p == box/'project' and p.resolve()==p and p!=source.parent and os.environ['LOCALAPPDATA']==str(box/'local')
assert box.parent.parent == Path(sys.argv[5]) and box.name=='private'
sys.path.insert(0,str(p)); key=Ed25519PrivateKey.generate()
from scripts.desktop import local,state_for
f=local(p/'scripts/research_grant.py'); b=f.read_bytes(); old=b"OWNER_PUBLIC_KEY = ''"
assert hashlib.sha256(b).hexdigest()==expected and b.count(old)==1
f.write_bytes(b.replace(old,b"OWNER_PUBLIC_KEY = '"+key.public_key().public_bytes_raw().hex().encode()+b"'"))
from scripts import research_owner as owner, research_grant as grant
state=state_for(p); step='acl'
try:
 grant.private_acl(box,state)
 step='recipient'; binding=grant.recipient_for(state)
 step='issue'; owner.issue(key, source, box/'signed', binding, 1, True)
 step='install'; owner.install(box/'signed'); grant.load(state)
 print(json.dumps({'ok':True}))
except Exception as e:
 frames=[(Path(x.filename).name,x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__) if Path(x.filename).is_relative_to(p)]
 print(json.dumps(dict(ok=False,step=step,exception=type(e).__name__,frames=frames,winerror=getattr(e,'winerror',None))))
 raise SystemExit(2)
"""


def provision(project,box,python,env):
    r=sp.run([python,'-I','-B','-c',OWNER,project,ROOT/'instance',box,PINS['scripts/research_grant.py'],SCRATCH],
             cwd=project,env=env,stdin=sp.DEVNULL,capture_output=True,timeout=120)
    if r.stdout.strip():
        RESULT['owner']=json.loads(r.stdout)
    need(r.returncode==0 and RESULT.get('owner',{}).get('ok'), 'owner_issue_or_install')
    RESULT['staged_qa_verifier_sha256']=digest((project/'scripts/research_grant.py').read_bytes())


@contextmanager
def opened(pw,project,box,env,mode):
    phase(mode+'_auto_open')
    profile=box/'chrome-isolated';profile.mkdir(mode=0o700)
    RESULT['chrome_profile']=str(profile)
    # The OS profile identity must be real on Windows; browser and app storage
    # remain redirected. The assigned program receives the URL from webbrowser.
    browser_cmd=(f'"{CHROME.as_posix()}" "--user-data-dir={profile.as_posix()}" --headless=new '
        '--remote-debugging-address=127.0.0.1 --remote-debugging-port=0 --disable-background-networking '
        '--disable-sync --disable-extensions --no-first-run --disable-component-update --disable-domain-reliability '
        '"--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost, EXCLUDE 127.0.0.1" --no-proxy-server %s')
    launch_env=dict(env,USERPROFILE=os.environ['USERPROFILE'],BROWSER=browser_cmd)
    # Refuse a new launch when a different scratch Chrome is still running.
    ps=Path(env['SYSTEMROOT'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
    query="$ErrorActionPreference='Stop'; if(Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | Where-Object { $_.CommandLine -like ('*'+$env:QA_SCRATCH+'*') -and $_.CommandLine -like '*--user-data-dir*' -and $_.CommandLine -notlike '*--type=*' }) {exit 5}"
    need(sp.run([ps,'-NoProfile','-NonInteractive','-Command',query],env=dict(launch_env,QA_SCRATCH=str(SCRATCH)),capture_output=True,timeout=12).returncode==0,'sibling_browser_active_or_unknown')
    start=time.monotonic();p=npm(project,launch_env,mode,wait=False);browser=None;bad=[]
    try:
        port_file=profile/'DevToolsActivePort';deadline=start+110
        while not port_file.is_file() and time.monotonic()<deadline:
            need(p.poll() is None, 'npm_exited_before_chrome');time.sleep(.2)
        need(port_file.is_file(),'no_port_in_assigned_profile');port=int(local(port_file).read_text().splitlines()[0])
        browser=pw.chromium.connect_over_cdp(f'http://127.0.0.1:{port}',timeout=15000,artifacts_dir=box/'downloads')
        ctx,=browser.contexts;ctx.set_default_timeout(25000);page,=ctx.pages
        page.wait_for_url(re.compile(r'^http://127\.0\.0\.1:[0-9]+/login$'));page.locator('input[name=username]').wait_for()
        origin=page.url.removesuffix('/login')
        def guard(route):
            if route.request.url.startswith(origin+'/'): route.continue_()
            else: bad.append(True);route.abort()
        ctx.route('**/*',guard)
        RESULT['launches'].append({'npm':mode,'auto_open':'Chrome via webbrowser.open/BROWSER','private_profile':True,
            'chrome':browser.version,'seconds_to_login':round(time.monotonic()-start,1)})
        yield page,origin
        need(not bad,'off_origin_page_request_blocked')
    finally:
        try:
            if browser:browser.close()
        finally:kill_tree(p)


def go(page,origin,path,status=200):
    r=page.goto(origin+path,wait_until='domcontentloaded'); need(r and r.status==status,'unexpected_http_'+str(r.status if r else None))


def login(page,origin,account,pwd,role):
    go(page,origin,'/login')
    form=page.locator('main form'); form.locator('[name=username]').fill(account)
    form.locator('[name=password]').fill(pwd)
    post={'status':None}
    def seen(response):
        if response.request.method=='POST' and urlsplit(response.url).path=='/login': post['status']=response.status
    page.on('response',seen)
    form.locator('button:not([type=button])').click()
    try:page.wait_for_url(origin+'/dashboard',timeout=12000)
    except Exception as exc:
        alert=page.get_by_role('alert'); visible=alert.count()>0
        RESULT['login_diagnostic']={'post_status':post['status'],'page_path':urlsplit(page.url).path,
            'known_login_rejection':bool(visible and alert.first.inner_text().strip()=='Nama pengguna atau kata sandi salah.')}
        raise CheckFailed('login_not_redirected_to_dashboard') from None
    need(role.upper() in page.locator('p.eyebrow').first.inner_text(),'dashboard_role')


def logout(page,origin):
    page.locator('form[action="/logout"] button').click();page.wait_for_url(origin+'/')


def counts(page, research):
    values=[int(t) for t in page.locator('.metrics strong').all_text_contents()]
    need(values[:3]==([110,5,550] if research else [64,5,320]),'mode_counts')
    need(page.get_by_text('MODE PENELITIAN — 110 ALTERNATIF' if research else 'MODE LATIHAN — DATA SINTETIS',exact=True).is_visible(),'mode_badge')
    return values


BASELINES = [('0088',77,33,5.614985989,1.944069882,31,29),('0080',77,33,6.076365553,2.057071685,33,33),
             ('0083',88,22,5.839389536,2.025612971,21,20),('0153',88,22,5.099123945,1.795616238,20,18)]


def individual(page,origin,case):
    digits,tr,te,total,median,mlp,dt=case
    go(page,origin,'/individual');page.locator('[name=digits]').fill(digits)
    page.locator('form[action="/individual"] button').click();page.wait_for_url(re.compile(r'/individual/[a-f0-9-]{36}$'))
    path=urlsplit(page.url).path
    obj=None
    for part,filename in [('lembar','lembar-individual.html'),('agregat','agregat-individual.json')]:
        with page.expect_download(timeout=20000) as pending: page.locator(f'a[href$="/{part}"]').click()
        dl=pending.value
        try:
            need(dl.suggested_filename==filename and dl.failure() is None,'download_incomplete')
            data=Path(dl.path()).read_bytes();need(len(data)<500000,'download_too_large')
            if part=='lembar':
                need(data.count(b'<article ')==3 and 'MODE PENELITIAN — 110 ALTERNATIF'.encode() in data and ('%.9f'%total).encode() in data and
                     ('<strong>'+digits+'</strong>').encode() in data,'worksheet_regression')
            else:
                obj=json.loads(data)
        finally: dl.delete()
    need(set(obj)=={'n_valid','n_excluded','split','status','models','threshold','n_train','n_test'} and
         obj['status']=='selesai' and (obj['n_valid'],obj['n_train'],obj['n_test'])==(110,tr,te) and
         abs(obj['threshold']-median)<1e-8,'aggregate_schema_or_split')
    m=obj['models'];need(set(m)=={'MLPClassifier','DecisionTreeClassifier'},'model_set')
    for model,wins in [('MLPClassifier',mlp),('DecisionTreeClassifier',dt)]:
        z=m[model];cm=z['confusion_matrix']
        need(set(z)=={'accuracy','macro','per_class','weighted_f1','confusion_matrix'} and
             sum(map(sum,cm))==te and cm[0][0]+cm[1][1]==wins and abs(z['accuracy']-wins/te)<1e-10,'model_regression')
    RESULT['individual'].append(dict(case=digits,valid=obj['n_valid'],train=tr,test=te,median_s=round(obj['threshold'],9),
                                     correct_mlp=mlp,correct_tree=dt,worksheet=True,aggregate=True))
    return path


def exercise(project,box,env,pw):
    no_ui=dict(env,BEASISWA_NONINTERACTIVE='1')
    localdir=Path(env['LOCALAPPDATA']);need(not any(localdir.iterdir()),'profile_not_clean')
    phase('cold_dev_no_grant'); initial=npm(project,no_ui,'dev',expect=2,timeout=380)
    need(b'Provision belum tersedia' in initial, 'not_an_absent_grant_denial')
    state,=localdir.glob('BeasiswaDesktop/*/runtime-v1.json'); state=state.parent
    vname=json.loads((state/'runtime-v1.json').read_bytes()); need(re.fullmatch(r'venv-[a-f0-9]{32}',vname),'venv_identity')
    python=local(state/vname/'Scripts/python.exe')
    phase('doctor');npm(project,env,'doctor'); RESULT['checks']['private_runtime']=True
    phase('absent_grant')
    need(not (state/'research').exists() and not (state/'latihan-v2').exists(),'denial_created_work');RESULT['checks']['no_fallback']=True
    phase('demo_startup');demo=npm(project,no_ui,'demo')
    need(b'alternatif=64 kriteria=5 penilaian=320' in demo,'incorrect_demo_counts')
    RESULT['checks']['demo_counts_startup']=[64,5,320]
    phase('signed_provision');provision(project,box,python,env)
    web=state/'research/web.sqlite3'; archive=state/'research/individual/individual.sqlite3'
    ids=[]; newpwd=secrets.token_urlsafe(24)
    with opened(pw,project,box,env,'dev') as (page,origin):
        phase('admin');login(page,origin,'admin','admin','admin');RESULT['checks']['research_counts']=counts(page,True)
        go(page,origin,'/manage/users');need(page.locator('tbody tr').count()==2,'fixture_account_count')
        go(page,origin,'/evaluasi');need(page.locator('article.model-card').count()==6,'group_evaluations_or_validation')
        RESULT['checks']['group_evaluations']=4
        go(page,origin,'/akun');need(page.locator('dd').last.inner_text()=='Admin','profile_role')
        phase('individual_admin');ids.extend(individual(page,origin,c) for c in BASELINES[:2]);logout(page,origin)
        phase('assessor');login(page,origin,'user','user','penilai');go(page,origin,'/manage/users',403)
        go(page,origin,'/individual');need(page.locator('ol li').count()==0,'history_not_private')
        for suffix in ('','/lembar','/agregat'):go(page,origin,ids[0]+suffix,404)
        RESULT['checks']['other_account_denials']=[404,404,404]
        phase('individual_assessor');ids.extend(individual(page,origin,c) for c in BASELINES[2:]);
        phase('change_profile');go(page,origin,'/akun');form=page.locator('main form')
        for field,val in [('current_password','user'),('password',newpwd),('confirm_password',newpwd)]:form.locator('[name='+field+']').fill(val)
        form.locator('button:not([type=button])').click();page.wait_for_url(origin+'/login')
        phase('profile_relogin');login(page,origin,'user',newpwd,'penilai');go(page,origin,'/individual')
        need(page.locator('ol li').count()==2,'history_after_restart');go(page,origin,ids[-1]);RESULT['checks']['password_and_history_after_relogin']=True
        phase('permission_withdrawn');inbox=state/'owner-provision-v1';held=box/'held';inbox.rename(held)
        try:
            for path in ('/individual',ids[-1],ids[-1]+'/lembar',ids[-1]+'/agregat'):go(page,origin,path,403)
            RESULT['checks']['withdrawn_permission_denials']=[403]*4
        finally:held.rename(inbox)
    phase('restart');before=digest(web.read_bytes());archive_hash=digest(archive.read_bytes());npm(project,no_ui,'dev');need(before==digest(web.read_bytes()) and archive_hash==digest(archive.read_bytes()),'restart_changed_work');RESULT['checks']['restart_work_preserved']=True
    phase('conflicting_install');before=digest(web.read_bytes());receipt=inbox/'grant.sig';old=receipt.read_bytes()
    receipt.write_bytes(bytes([old[0]^1])+old[1:]);
    try: npm(project,no_ui,'dev',expect=2);need(digest(web.read_bytes())==before,'invalid_grant_changed_work')
    finally:receipt.write_bytes(old)
    RESULT['checks']['bad_signature_preserved_work']=True
    marker=web.parent/'desktop-ready';saved=marker.read_bytes();marker.write_bytes(b'conflicting-installation')
    try: npm(project,no_ui,'dev',expect=2);need(digest(web.read_bytes())==before,'conflict_changed_work')
    finally:marker.write_bytes(saved)
    RESULT['checks']['conflicting_work_not_replaced']=True
    phase('corrupt_work');held=box/'original-work';web.rename(held);web.write_bytes(b'fixture: invalid sqlite');
    try: npm(project,no_ui,'dev',expect=2);need(web.read_bytes()==b'fixture: invalid sqlite','corrupt_work_replaced')
    finally:web.unlink();held.rename(web)
    RESULT['checks']['corrupt_work_not_replaced']=True
    need(archive.is_file() and all((project/n).is_file() for n in PINS),'missing_final_file')
    actual={p.relative_to(project).as_posix() for p in project.rglob('*') if p.is_file()}
    need(actual==set(PINS),'artifacts_in_staged_project');RESULT['checks']['no_copied_caches']=True



def warm_exercise(project,box,env,pw):
    # Explicit opt-in for a manager-provided, same-host signed QA installation.
    # No account reset, key replacement, signing, inbox moves or WORK corruption.
    state=project.parent/'simulated local app data';local(state);local(project)
    need(project.is_relative_to(SCRATCH) and project.name=='Fresh source update for signed npm' and
         project.parent.name=='Beasiswa QA 32lplfry' and not (project/'.git').exists(),'not_authorized_warm_fixture')
    env['LOCALAPPDATA']=str(state)
    for name in PINS: local(project/name)
    RESULT['fingerprints']={n:digest((project/n).read_bytes()) for n in PINS}
    RESULT['source_manifest_sha256']=digest(json.dumps(RESULT['fingerprints'],sort_keys=True).encode())
    RESULT['warm']=True
    with opened(pw,project,box,env,'dev') as (page,origin):
        refs=[]
        for account,role,subset in [('admin','admin',BASELINES[:2]),('user','penilai',BASELINES[2:])]:
            phase('warm_'+role+'_login');login(page,origin,account,account,role)
            RESULT['checks']['research_counts']=counts(page,True)
            go(page,origin,'/akun');need(page.locator('dd').last.inner_text().casefold()==role,'profile_role')
            RESULT['checks'][role+'_profile']=True
            if role=='admin':
                go(page,origin,'/evaluasi');need(page.locator('article.model-card').count()==6,'group_evaluation')
                go(page,origin,'/manage/users');RESULT['checks']['admin_users_status']=200
            else:
                go(page,origin,'/manage/users',403);RESULT['checks']['assessor_users_status']=403
                for suffix in ('','/lembar','/agregat'):go(page,origin,refs[0]+suffix,404)
                RESULT['checks']['other_account_denials']=[404]*3
            for c in subset:
                phase('warm_individual_'+c[0]);refs.append(individual(page,origin,c))
            logout(page,origin)


def main():
    global NODE,NPM,CHROME
    from playwright.sync_api import sync_playwright
    need(os.name=='nt' and sys.version_info[:3]==(3,13,15) and version('playwright')=='1.66.0','wrong_test_runtime')
    NODE=Path(shutil.which('node.exe')); NPM=NODE.parent/'node_modules/npm/bin/npm-cli.js'
    CHROME=next(p for k in ('ProgramFiles','ProgramFiles(x86)','LOCALAPPDATA') if (p:=Path(os.environ[k])/'Google/Chrome/Application/chrome.exe').is_file())
    need(NPM.is_file(),'npm_cli_missing');local(SCRATCH)
    need(not any((p/'.git').exists() for p in (SCRATCH,*SCRATCH.parents)),'scratch_in_checkout')
    evidence=Path(tempfile.mkdtemp(dir=SCRATCH,prefix='portable-qa-'));box=evidence/'private';box.mkdir(mode=0o700)
    project=box/'project'; report=evidence/'evidence.json';RESULT['evidence']=str(report)
    RESULT['fingerprints']=PINS
    RESULT['harness_sha256']=digest(Path(__file__).read_bytes())
    try:
        env=environment(box)
        warm_run=len(sys.argv)==4
        if warm_run:
            project=Path(sys.argv[3]).absolute()
        else:
            phase('stage');stage(project)
        # Playwright driver inherits these from the tester, including temp for its pipe artifacts.
        for k in ('TMP','TEMP','TMPDIR'):os.environ[k]=env[k]
        tempfile.tempdir=env['TEMP'];os.environ.pop('DEBUG',None);os.environ.pop('PWDEBUG',None)
        with sync_playwright() as pw:(warm_exercise if warm_run else exercise)(project,box,env,pw)
    except Exception as exc:
        import traceback
        RESULT['errors'].append(dict(phase=PHASE,error=str(exc) if isinstance(exc,CheckFailed) else type(exc).__name__,
            harness_line=[x.lineno for x in traceback.extract_tb(exc.__traceback__) if x.filename==__file__][-1:]))
    finally:
        for attempt in range(4):
            try:shutil.rmtree(box);break
            except OSError:time.sleep(1)
        RESULT['private_tree_removed']=not box.exists(); RESULT['pass']=not RESULT['errors'] and RESULT['private_tree_removed']
        report.write_text(json.dumps(RESULT,indent=2,sort_keys=True),encoding='utf-8')
        print(json.dumps({k:v for k,v in RESULT.items() if k!='fingerprints'},sort_keys=True))
    return 0 if RESULT['pass'] else 1


if __name__=='__main__':
    if not (sys.argv[1:]==['--same-host-qa'] or (len(sys.argv)==4 and sys.argv[1:3]==['--same-host-qa','--warm'])):raise SystemExit('Requires explicit --same-host-qa (private local test only).')
    raise SystemExit(main())
