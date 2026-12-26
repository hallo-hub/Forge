@echo off
cd /d "%~dp0"
where python >nul 2>nul || (echo Python 3.10+ fehlt: https://www.python.org/downloads/ & pause & exit /b 1)
python -c "import sys; sys.exit(sys.version_info < (3, 10))" || (echo Python ist zu alt, 3.10+ noetig & pause & exit /b 1)
if not exist .venv python -m venv .venv || (pause & exit /b 1)
.venv\Scripts\python -m pip install -r requirements-dev.txt || (pause & exit /b 1)
echo Fertig. Starte mit start.bat
pause
