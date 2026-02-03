@echo off
setlocal

REM Move to repo root (parent of scripts/)
cd /d "%~dp0.."

echo == Installing Python dependencies ==
python --version
if errorlevel 1 (
  echo ERROR: Python is not available in PATH.
  exit /b 1
)

REM Upgrade pip (optional but often helpful)
python -m pip install --upgrade pip

REM Install requirements
python -m pip install -r code\requirements.txt
if errorlevel 1 (
  echo ERROR: pip install failed.
  exit /b 1
)

echo.
echo ✅ Dependencies installed successfully.
echo You can now run: scripts\reproduce_all.bat
exit /b 0
