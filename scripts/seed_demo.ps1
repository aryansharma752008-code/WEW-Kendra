$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$backend = Join-Path $root "backend"
$python = Join-Path $backend "venv\Scripts\python.exe"
if (-not (Test-Path $python)) { throw "Run .\scripts\setup.ps1 first." }

Push-Location $backend
try {
@'
from app.services.demo_environment import locations, list_scenarios, build_environment

assert len(locations()) >= 40
assert len(list_scenarios()) == 13
sample = build_environment(location_id="delhi")
print("Validated {} synthetic Indian locations and {} scenarios. Sample combined risk: {}/100.".format(
    len(locations()), len(list_scenarios()), sample["risk_assessment"]["combined_risk_score"]
))
'@ | & $python -
    if ($LASTEXITCODE -ne 0) { throw "Demo catalog validation failed." }
    Write-Warning "Catalog profiles are generated deterministically at request time. This script validates the catalog; it does not seed a database."
} finally {
    Pop-Location
}
