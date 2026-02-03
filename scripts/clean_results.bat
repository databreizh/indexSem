@echo off
setlocal

cd /d "%~dp0.."

echo == Cleaning generated outputs ==

REM Remove processed results
if exist results\processed (
  del /q results\processed\* 2>nul
)

REM Remove raw results
if exist results\raw (
  del /q results\raw\* 2>nul
)

REM Remove generated figures
if exist paper\figures (
  del /q paper\figures\*.png 2>nul
)

REM Remove generated tables
if exist paper\tables (
  del /q paper\tables\*.tex 2>nul
)

echo ✅ Clean done.
exit /b 0
