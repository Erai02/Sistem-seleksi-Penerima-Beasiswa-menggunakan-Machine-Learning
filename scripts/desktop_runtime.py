"""Bootstrap from the system interpreter; never activate or repair a checkout venv."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from uuid import uuid4

ROOT = Path(__file__).absolute().parents[1]
if __name__ == '__main__':
    sys.path.insert(0, str(ROOT))  # -I -B: import only from this installation
from scripts.desktop import local, state_for

LOCK = ROOT / 'requirements-win-py315.lock'


def quiet(args, **kwargs):
    return subprocess.run(args, check=True, stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, text=True, timeout=300, **kwargs).stdout.strip()


def locked_python(exe, lock):
    # Check interpreter identity and all pinned distributions, without importing the app.
    check = """import sys, importlib.metadata as m
from pathlib import Path
folder = Path(sys.argv[1])
assert sys.version_info[:2] == (3, 15) and sys.version_info[:3] >= (3, 15, 3)
assert sys.version_info.releaselevel == 'final' and sys.maxsize > 2**32
assert Path(sys.prefix) == folder and sys.prefix != sys.base_prefix
for line in Path(sys.argv[2]).read_text('ascii').splitlines():
 if line and not line.startswith('#'):
  name, version = line.split('=='); assert m.version(name) == version
"""
    quiet([exe, '-I', '-B', '-c', check, exe.parents[1], lock], cwd=exe.parents[1])
    return exe


def existing_runtime(state, lock):
    # The pointer is data, not a command or a path to an arbitrary interpreter.
    marker = local(state / 'runtime-v1.json')
    if not marker.is_file():
        return None
    try:
        name = json.loads(marker.read_text('ascii'))
        if not isinstance(name, str) or not re.fullmatch('venv-[a-f0-9]{32}', name):
            return None
        base = local(state / name)
        owner = local(base / 'desktop-owner').read_text('utf-8')
        if owner != str(state) or not local(base / 'pyvenv.cfg').is_file():
            return None
        return locked_python(local(base / 'Scripts/python.exe'), lock)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def find_python(state):
    # Prefer an existing 64-bit stable interpreter. Never replace global Python.
    check = ('import sys; v=sys.version_info; '
             'assert v[:2]==(3,15) and v[:3]>=(3,15,3) and v.releaselevel=="final" and sys.maxsize>2**32; '
             'print(sys.executable)')
    private = local(state / 'python-3.15.3' / 'python.exe')
    candidates = [[sys.executable]]
    if private.is_file():
        candidates.append([private])
    if shutil.which('py'):
        candidates.append(['py', '-3.15'])
    if shutil.which('uv'):
        candidates.append(['uv', 'run', '--offline', '--no-project', '--no-config',
                           '--no-python-downloads', '--python', '3.15', 'python'])
    for command in candidates:
        try:
            return quiet([*command, '-I', '-B', '-c', check], cwd=state)
        except (OSError, subprocess.CalledProcessError):
            continue
    manager = shutil.which('pymanager')
    if manager and not private.parent.exists():
        print('Menyiapkan Python 3.15.3 khusus proyek lewat Python Install Manager...', flush=True)
        try:
            quiet([manager, 'install', '--target', private.parent, '3.15.3'], cwd=state)
            return quiet([private, '-I', '-B', '-c', check], cwd=state)
        except (OSError, subprocess.CalledProcessError):
            pass
    raise RuntimeError('Pasang Python 3.15.3 64-bit dari python.org atau gunakan pymanager install 3.15.3.')


def new_runtime(state, lock):
    python = find_python(state)
    uv = shutil.which('uv')
    base = state / ('venv-' + uuid4().hex)
    base.mkdir(mode=0o700)
    exe = base / 'Scripts/python.exe'
    if uv:
        quiet([uv, 'venv', '--no-project', '--no-config', '--no-python-downloads',
               '--python', python, base], cwd=state)
        quiet([uv, 'pip', 'install', '--no-config', '--only-binary', ':all:', '--link-mode', 'copy',
               '--python', exe, '-r', lock], cwd=state)
    else:
        quiet([python, '-I', '-B', '-m', 'venv', base], cwd=state)
        quiet([exe, '-I', '-B', '-m', 'pip', '--isolated', 'install', '--no-input',
               '--no-compile', '--only-binary=:all:', '-r', lock], cwd=state)
    locked_python(exe, lock)
    (base / 'desktop-owner').write_text(str(state), encoding='utf-8')
    marker = local(state / 'runtime-v1.json')
    pending = state / (base.name + '.json')
    with pending.open('x', encoding='ascii') as stream:
        json.dump(base.name, stream)
    if marker.exists():
        shutil.copyfile(marker, state / ('old-runtime-' + uuid4().hex + '.json'))
    pending.replace(marker)
    return exe


def test_tree(project, dest):
    patterns = ('*.bat', 'requirements-win-py315.lock', 'app/*.py', 'app/templates/**/*.html',
                'app/static/**/*.css', 'app/static/**/*.js', 'ml/*.py', 'ml/group_mlp.json', 'ml/demo_mlp.json', 'scripts/*.py', 'scripts/launch.cmd',
                'scripts/laporan/*.py', 'tests/test_*.py', 'database/*.py',
                'database/integrasi_v1.sql', 'database/tests/test_*.py')
    for pattern in patterns:
        for source in project.glob(pattern):
            if source.suffix == '.bat' and source.name not in (
                    'SETUP.bat', 'RUN_WEBSITE.bat', 'RUN_DEMO.bat', 'RUN_TESTS.bat'):
                continue
            local(source)
            target = dest / source.relative_to(project)
            target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            shutil.copyfile(source, target)


def run_tests(python, state):
    # Tests may create instance/ or new files. The runner sees no live datasets.
    with tempfile.TemporaryDirectory(dir=state, prefix='test copy ') as tmp:
        copy = Path(tmp) / 'project'; copy.mkdir(mode=0o700); test_tree(ROOT, copy)
        temp = Path(tmp) / 'scratch'; temp.mkdir(mode=0o700)
        env = dict(os.environ, TEMP=str(temp), TMP=str(temp), TMPDIR=str(temp),
                   PYTEST_DISABLE_PLUGIN_AUTOLOAD='1', PYTHONPATH='', PYTEST_ADDOPTS='')
        env.pop('UJI_MYSQLD', None)  # separate opt-in integration suite
        return subprocess.run([python, '-B', '-m', 'pytest', '-q', '--tb=line', '-p', 'no:cacheprovider',
                               'tests', 'database/tests'], cwd=copy, env=env).returncode


def main(mode):
    if mode not in ('setup', 'research', 'demo', 'tests') or os.name != 'nt':
        raise ValueError('Gunakan launcher Windows.')
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    for key in ('PYTHONPATH', 'PYTHONHOME', 'VIRTUAL_ENV', 'DATABASE_URL', 'SECRET_KEY', 'COOKIE_SECURE',
                'FLASK_DEBUG', 'FLASK_ENV', 'RELATIONAL_DATABASE_URL', 'RELATIONAL_SNAPSHOT', 'VALIDATION_SNAPSHOT'):
        os.environ.pop(key, None)
    state = state_for(ROOT)
    python = existing_runtime(state, LOCK)
    if python is None:
        print('Menyiapkan lingkungan lokal dan paket dari requirements-win-py315.lock. Tunggu hingga selesai.', flush=True)
        python = new_runtime(state, LOCK)
    print('Lingkungan proyek:', quiet([python, '-I', '-B', '--version']), flush=True)
    if mode == 'tests':
        return run_tests(python, state)
    return subprocess.run([python, '-I', '-B', ROOT / 'scripts/desktop.py', mode], cwd=state).returncode


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv[1]))
    except KeyboardInterrupt:
        raise SystemExit(130)
    except (ValueError, RuntimeError) as error:
        print(f'Peluncur berhenti. {error}')
        raise SystemExit(2)
    except subprocess.TimeoutExpired:
        print('Waktu instalasi habis. Periksa koneksi ke sumber paket dan ulangi SETUP.bat.')
        raise SystemExit(2)
    except subprocess.CalledProcessError as error:
        step = 'instalasi paket' if 'install' in error.cmd else 'pemeriksaan Python dan versi paket'
        print(f'Gagal pada tahap {step}. Periksa Python 3.15.3, koneksi PyPI dan requirements-win-py315.lock.')
        raise SystemExit(2)
    except OSError as error:
        print(f'Gagal mengakses {error.filename or "folder instalasi"}. {error.strerror}')
        raise SystemExit(2)
