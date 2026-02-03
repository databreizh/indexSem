@echo off
setlocal ENABLEDELAYEDEXPANSION

REM Move to repo root (parent of scripts/)
cd /d "%~dp0.."

echo == Reproducing artifact results (Windows) ==
echo Working dir: %CD%
echo.

REM Optional: show python version
python --version
if errorlevel 1 (
  echo ERROR: Python is not available in PATH.
  exit /b 1
)

REM Run experiments as modules (requires experiments/__init__.py and code/__init__.py)
python -m experiments.run_query_time
if errorlevel 1 goto :fail

python -m experiments.run_mrr
if errorlevel 1 goto :fail

python -m experiments.run_storage_overhead
if errorlevel 1 goto :fail

python -m experiments.ablation_sem_vs_hyb
if errorlevel 1 goto :fail

echo.
echo == Done ==
echo Check outputs:
echo  - results\processed\
echo  - paper\figures\
echo  - paper\tables\
echo.
exit /b 0

:fail
echo.
echo ERROR: Reproduction failed. See logs above.
exit /b 1
