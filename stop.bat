@echo off
rem Stops the background recorder started by start.bat.
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'pythonw.exe' -and $_.CommandLine -like '*cliphist.py*watch*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"
echo cliphist stopped.
timeout /t 2 >nul
