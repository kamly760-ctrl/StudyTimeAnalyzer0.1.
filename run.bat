@echo off
cd /d "%~dp0"
set PY=python
where python >nul 2>nul || set PY=py
%PY% --version >nul 2>nul || (echo Python is not installed. Install it from python.org and tick "Add Python to PATH". & pause & exit /b 1)
echo Installing requirements (first time only)...
%PY% -m pip install -r requirements.txt
%PY% main.py
if errorlevel 1 pause
