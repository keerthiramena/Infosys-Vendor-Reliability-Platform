@echo off
title Vendor Reliability Intelligence Platform Launcher
color 0A
cls

echo ======================================================================
echo    STARTING VENDOR RELIABILITY INTELLIGENCE PLATFORM
echo ======================================================================
echo.

cd /d "%~dp0"

:: 1. Check Python
if exist ".venv\Scripts\python.exe" (
    set "PYTHON_EXE=.venv\Scripts\python.exe"
) else if exist "venv\Scripts\python.exe" (
    set "PYTHON_EXE=venv\Scripts\python.exe"
) else (
    set "PYTHON_EXE=python"
)

echo [1/3] Using Python: %PYTHON_EXE%
echo [2/3] Starting Backend (FastAPI on http://127.0.0.1:8000)...
echo [3/3] Starting Frontend (Angular on http://localhost:4200)...
echo.
echo ======================================================================
echo  The application will automatically open in your browser in 5 seconds!
echo  DO NOT CLOSE THIS WINDOW while using the platform.
echo ======================================================================
echo.

%PYTHON_EXE% run.py
pause
