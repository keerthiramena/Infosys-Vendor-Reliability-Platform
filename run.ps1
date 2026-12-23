# Vendor Reliability Intelligence Platform PowerShell Launcher
Set-Location -Path $PSScriptRoot

$pythonExe = "python"
if (Test-Path ".\.venv\Scripts\python.exe") {
    $pythonExe = ".\.venv\Scripts\python.exe"
} elseif (Test-Path ".\venv\Scripts\python.exe") {
    $pythonExe = ".\venv\Scripts\python.exe"
}

Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "  Vendor Reliability Intelligence Platform Launcher" -ForegroundColor Green
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Using Python: $pythonExe" -ForegroundColor Yellow

& $pythonExe run.py
