@echo off
title SPK Beasiswa - RUN_DEMO
echo [RUN_DEMO.bat] Membuka website latihan...
echo Tunggu browser terbuka. Biarkan jendela ini terbuka selama website digunakan.
setlocal DisableDelayedExpansion
set "PYTHONDONTWRITEBYTECODE=1"
set "PYLAUNCHER_ALLOW_INSTALL="
set "PYLAUNCHER_ALWAYS_INSTALL="
set "VIRTUAL_ENV="
set "helper=%~dp0scripts\desktop_runtime.py"
py -3.13 -I -B -c "pass" >nul 2>&1
if not errorlevel 1 goto py313
python -I -B -c "import sys;sys.exit(sys.version_info[:2] < (3,10))" >nul 2>&1
if not errorlevel 1 goto python
where uv.exe >nul 2>&1
if errorlevel 1 goto missing
uv run --offline --no-project --no-config --no-python-downloads --python 3.13 python -I -B "%helper%" demo
goto done
:py313
py -3.13 -I -B "%helper%" demo
goto done
:python
python -I -B "%helper%" demo
goto done
:missing
echo Perlu Python 3.13 lokal. Pasang Python dan jalankan SETUP.bat.
exit /b 2
:done
set "rc=%errorlevel%"
if not "%BEASISWA_NONINTERACTIVE%"=="1" if not "%rc%"=="0" pause

exit /b %rc%
