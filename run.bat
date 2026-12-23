@echo off
setlocal
cd /d "%~dp0"
echo ========================================================
echo   Vendor Reliability Intelligence Platform Launcher
echo ========================================================

:: Check for Python in .venv
if exist ".venv\Scripts\python.exe" (
    set "PYTHON_EXE=.venv\Scripts\python.exe"
) else if exist "venv\Scripts\python.exe" (
    set "PYTHON_EXE=venv\Scripts\python.exe"
) else (
    set "PYTHON_EXE=python"
)

echo Using Python: %PYTHON_EXE%
%PYTHON_EXE% run.py
