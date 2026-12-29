$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$backend = Join-Path $root "backend"
$python = Join-Path $backend "venv\Scripts\python.exe"
if (-not (Test-Path $python)) { throw "Backend environment is missing. Run .\scripts\setup.ps1 first." }

$port = 8001
$envPath = Join-Path $backend ".env"
if (Test-Path $envPath) {
    $portSetting = Select-String -Path $envPath -Pattern '^API_PORT=(\d+)$' | Select-Object -First 1
    if ($portSetting -and $portSetting.Matches[0].Groups[1].Value -match '^\d+$') {
        $port = [int]$portSetting.Matches[0].Groups[1].Value
    }
}
$probe = New-Object System.Net.Sockets.TcpClient
$portInUse = $false
try {
    $probe.Connect("127.0.0.1", $port)
    $portInUse = $true
} catch [System.Net.Sockets.SocketException] {
} finally {
    $probe.Close()
}
if ($portInUse) { throw "Port $port is already occupied. Set a free API_PORT in backend\.env." }

$server = Start-Process -FilePath $python -ArgumentList "-m uvicorn app.main:app --host 127.0.0.1 --port $port" -WorkingDirectory $backend -PassThru
$ready = $false
for ($attempt = 0; $attempt -lt 30; $attempt++) {
    Start-Sleep -Seconds 1
    try {
        $response = Invoke-RestMethod -Uri "http://127.0.0.1:$port/api/health" -TimeoutSec 2
        if ($response.status -eq "healthy") { $ready = $true; break }
    } catch { }
    if ($server.HasExited) { throw "Uvicorn exited before becoming ready. Inspect the server window for the error." }
}
if (-not $ready) {
    Stop-Process -Id $server.Id
    throw "Backend did not become ready within 30 seconds."
}
Write-Output "WEW Kendra is running at http://127.0.0.1:$port"
Write-Output "API docs: http://127.0.0.1:$port/docs"
Write-Output "Backend process ID: $($server.Id)"
