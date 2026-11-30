@echo off
setlocal
cd /d "%~dp0"
title Florence Chat By Den Zidans - Native Windows
color 0B
if exist "venv-native\Scripts\python.exe" goto run
py -3.12 -m venv venv-native
if errorlevel 1 goto error
:run
"venv-native\Scripts\python.exe" start_native.py %*
if errorlevel 1 goto error
exit /b 0
:error
echo Florence failed to start. Check the error above. Python 3.12 x64 is required.
pause
exit /b 1
