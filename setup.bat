@echo off
setlocal
cd /d "%~dp0"

if exist "%ProgramFiles%\nodejs\npm.cmd" set "PATH=%ProgramFiles%\nodejs;%PATH%"
if exist "%LOCALAPPDATA%\Programs\Python\Launcher\py.exe" set "PATH=%LOCALAPPDATA%\Programs\Python\Launcher;%PATH%"

echo ============================================
echo   EVERKEEP - first-time setup
echo ============================================
echo.

set "PYTHON=python"
where py >nul 2>nul
if not errorlevel 1 set "PYTHON=py -3"

%PYTHON% -c "import sys" >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python 3.11+ was not found.
  echo Install it from https://www.python.org/downloads/
  echo and enable "Add python.exe to PATH" during installation.
  pause
  exit /b 1
)

where npm >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Node.js / npm was not found on PATH.
  echo Install the Node.js LTS release from https://nodejs.org/
  pause
  exit /b 1
)

if not exist "backend\.venv\Scripts\python.exe" (
  echo [1/4] Creating Python virtual environment...
  %PYTHON% -m venv backend\.venv
  if errorlevel 1 goto :failed
) else (
  echo [1/4] Python virtual environment already exists.
)

echo [2/4] Installing backend dependencies...
"backend\.venv\Scripts\python.exe" -m pip install --upgrade pip
"backend\.venv\Scripts\python.exe" -m pip install --no-binary sqlalchemy -r backend\requirements.txt
if errorlevel 1 goto :failed

echo [3/4] Installing frontend dependencies...
pushd frontend
call npm install
if errorlevel 1 (
  popd
  goto :failed
)

echo [4/4] Verifying the production build...
call npm run build
if errorlevel 1 (
  popd
  goto :failed
)
popd

if not exist "backend\data\everkeep.db" (
  echo Seeding the demo archive...
  pushd backend
  ".venv\Scripts\python.exe" -m app.seed
  popd
)

echo.
echo Setup complete. Double-click start.bat to launch Everkeep.
pause
exit /b 0

:failed
echo.
echo [ERROR] Setup failed. Review the messages above.
pause
exit /b 1
