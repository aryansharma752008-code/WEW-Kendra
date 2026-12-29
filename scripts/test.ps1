$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$python = Join-Path $root "backend\venv\Scripts\python.exe"
if (-not (Test-Path $python)) { throw "Run .\scripts\setup.ps1 first." }

& $python -m pytest (Join-Path $root "backend\tests") -q
if ($LASTEXITCODE -ne 0) { throw "Backend tests failed." }

if (Get-Command node -ErrorAction SilentlyContinue) {
    node --check (Join-Path $root "frontend\app.js")
    if ($LASTEXITCODE -ne 0) { throw "Frontend JavaScript syntax check failed." }
}
Write-Output "Backend tests and available frontend syntax checks passed."
