@echo off
title Plant Disease Detection - Launcher

echo ==========================================
echo  Plant Disease Detection System
echo ==========================================
echo.
echo  Starting backend server...
echo.

start "Backend Server" cmd /k "cd /d %~dp0Backend && python app.py"

echo  Waiting 15 seconds for model to load...
timeout /t 15 /nobreak >nul

echo  Starting frontend server...
echo.

start "Frontend Server" cmd /k "cd /d %~dp0 && python -m http.server 5500"

timeout /t 3 /nobreak >nul

echo  Opening browser...
start http://localhost:5500/index.html

echo.
echo ==========================================
echo  System is ready!
echo ==========================================
echo.
echo  Backend:  http://localhost:7860
echo  Frontend: http://localhost:5500
echo.
echo  Close this window when done.
pause