@echo off
rem Double-click: open the cliphist_files folder (one text file per day).
rem With arguments it runs a command, e.g.:  cliphist list   cliphist search github   cliphist copy 3
rem Run start.bat once first.
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Please run start.bat first.
    pause
    exit /b 1
)
if "%~1"=="" (
    ".venv\Scripts\python.exe" cliphist.py view
) else (
    ".venv\Scripts\python.exe" cliphist.py %*
)
