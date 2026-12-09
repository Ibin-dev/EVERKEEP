@echo off
setlocal
cd /d "%~dp0"

if not exist "%ProgramFiles%\nodejs\npm.cmd" goto :node_ready
set "PATH=%ProgramFiles%\nodejs;%PATH%"
:node_ready

if not exist "backend\.venv\Scripts\python.exe" (
  echo Backend dependencies are missing. Run setup.bat first.
  pause
  exit /b 1
)
if not exist "frontend\node_modules" (
  echo Frontend dependencies are missing. Run setup.bat first.
  pause
  exit /b 1
)

echo Starting Everkeep...
echo   API  http://127.0.0.1:8010
echo   Web  http://localhost:5173
echo.
echo Close both Everkeep terminal windows to stop the app.
echo.

start "Everkeep API (8010)" /D "%~dp0backend" cmd /k ".venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8010"
start "Everkeep Web (5173)" /D "%~dp0frontend" cmd /k "npm run dev"

echo Waiting for services...
set /a tries=0
:waitapi
curl -s -o nul http://127.0.0.1:8010/api/health
if not errorlevel 1 goto waitweb
set /a tries+=1
if %tries% geq 30 goto open
ping -n 2 127.0.0.1 >nul
goto waitapi

:waitweb
set /a tries=0
:waitwebloop
curl -s -o nul http://localhost:5173
if not errorlevel 1 goto open
set /a tries+=1
if %tries% geq 45 goto open
ping -n 2 127.0.0.1 >nul
goto waitwebloop

:open
start "" http://localhost:5173
exit /b 0
