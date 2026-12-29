$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$backend = Join-Path $root "backend"
$pythonCommand = Get-Command python -ErrorAction Stop
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Warning "Node.js is not installed. This repository's current frontend is static HTML/CSS/JavaScript and does not require npm."
}

$venvPython = Join-Path $backend "venv\Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    & $pythonCommand.Source -m venv (Join-Path $backend "venv")
    if ($LASTEXITCODE -ne 0) { throw "Could not create backend virtual environment." }
}

& $venvPython -m pip install -r (Join-Path $backend "requirements.txt")
if ($LASTEXITCODE -ne 0) { throw "Backend dependency installation failed." }

$envPath = Join-Path $backend ".env"
if (-not (Test-Path $envPath)) {
    Copy-Item (Join-Path $backend ".env.example") $envPath
    Write-Output "Created backend\.env from the safe template. Existing environment files were not overwritten."
}

Push-Location $backend
try {
    $databaseBackend = & $venvPython -c "from app.db.config import get_database_url; print(get_database_url().get_backend_name())"
    if ($LASTEXITCODE -ne 0) { throw "Could not read the configured database backend." }
    if ($databaseBackend -eq "sqlite") {
        & $venvPython -c "from app.db.database import get_engine; get_engine(); print('Local SQLite database initialized.')"
        if ($LASTEXITCODE -ne 0) { throw "Could not initialize the local SQLite database." }
    } elseif ($databaseBackend -eq "postgresql") {
        & (Join-Path $backend "venv\Scripts\alembic.exe") upgrade head
        if ($LASTEXITCODE -ne 0) { throw "PostgreSQL/PostGIS migrations failed." }
    } else {
        throw "Unsupported database backend: $databaseBackend"
    }
} finally {
    Pop-Location
}

Write-Output "Setup completed. The local synthetic environment needs no weather API key."
Write-Output "Optional Gemini: set GEMINI_API_KEY and GEMINI_MODEL in backend\.env."
Write-Output "Authentication, profiles, saved locations and citizen reports are ready on local SQLite."
Write-Output "Start with: .\scripts\start.ps1"
