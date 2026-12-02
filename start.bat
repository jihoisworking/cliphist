@echo off
rem Double-click to start recording the clipboard in the background.
rem First run sets everything up automatically (needs Python installed).
rem The window closes by itself; recording keeps going. Use stop.bat to stop it.
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 goto nopython

if not exist ".venv\Scripts\python.exe" (
    echo Setting up for the first time...
    python -m venv .venv
)
".venv\Scripts\python.exe" -m pip install -q -r requirements.txt

start "" ".venv\Scripts\pythonw.exe" cliphist.py watch
echo cliphist is running in the background.
echo You can close this window. Run stop.bat to stop it.
timeout /t 3 >nul
exit /b 0

:nopython
echo Python was not found.
echo Install it from https://www.python.org/downloads/
echo and check "Add python.exe to PATH" during setup.
pause
exit /b 1
