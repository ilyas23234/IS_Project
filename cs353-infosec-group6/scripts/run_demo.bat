@echo off
rem Start the CS353 Group 6 local assessment dashboard (own lab network only).
cd /d "%~dp0.."
if "%PORT%"=="" set PORT=8000
echo Starting dashboard backend on http://127.0.0.1:%PORT%
echo Open that address in your browser. Press Ctrl+C to stop.
python src\server.py
pause
