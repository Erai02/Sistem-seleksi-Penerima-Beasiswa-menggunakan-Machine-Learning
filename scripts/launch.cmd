@echo off
setlocal DisableDelayedExpansion
set "PYTHONDONTWRITEBYTECODE=1"
set "PYLAUNCHER_ALLOW_INSTALL="
set "PYLAUNCHER_ALWAYS_INSTALL="
set "VIRTUAL_ENV="
set "helper=%~dp0desktop_runtime.py"
set "mode=%~1"
if "%mode%"=="research" echo Membuka website penelitian. Biarkan jendela ini terbuka.
if "%mode%"=="demo" echo Membuka website penelitian. Biarkan jendela ini terbuka.
if "%mode%"=="setup" echo Memeriksa instalasi...
if "%mode%"=="tests" echo Menjalankan pengujian...
py -3.15 -I -B -c "pass" >nul 2>&1
if not errorlevel 1 goto py315
python -I -B -c "import sys;sys.exit(sys.version_info[:2] < (3,10))" >nul 2>&1
if not errorlevel 1 goto python
where uv.exe >nul 2>&1
if errorlevel 1 goto missing
uv run --offline --no-project --no-config --no-python-downloads --python 3.15 python -I -B "%helper%" "%mode%"
goto done
:py315
py -3.15 -I -B "%helper%" "%mode%"
goto done
:python
python -I -B "%helper%" "%mode%"
goto done
:missing
echo Pasang Python Install Manager dari python.org, lalu jalankan pymanager install 3.15.3
set "rc=2"
goto finish
:done
set "rc=%errorlevel%"
:finish
if "%BEASISWA_NONINTERACTIVE%"=="1" exit /b %rc%
if not "%rc%"=="0" goto wait
if "%mode%"=="setup" goto wait
if "%mode%"=="tests" goto wait
exit /b 0
:wait
pause
exit /b %rc%
