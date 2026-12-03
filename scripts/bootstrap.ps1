# Run from any directory. Uses this checkout's isolated virtual environment.
[CmdletBinding()] param([string]$Python = 'python')
$ErrorActionPreference = 'Stop'
function Invoke-Checked([string]$Exe, [string[]]$Arguments) {
    & $Exe @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Exe failed ($LASTEXITCODE)" }
}
Push-Location (Split-Path $PSScriptRoot -Parent)
try {
    if ($env:DATABASE_URL) { throw 'Unset DATABASE_URL first. Bootstrap only prepares the local demo database.' }
    $venv = Join-Path (Get-Location) '.venv/Scripts/python.exe'
    if (!(Test-Path $venv)) { Invoke-Checked $Python @('-m','venv','.venv') }
    Invoke-Checked $venv @('-c','import sys; assert sys.version_info[:2] == (3,12), sys.version')
    Invoke-Checked $venv @('-m','pip','install','-c','constraints.txt','-r','requirements-dev.in')
    Invoke-Checked $venv @('-m','alembic','upgrade','head')
    Invoke-Checked $venv @('-m','server.seed')
    Invoke-Checked 'npm.cmd' @('--prefix','web','ci')
    Write-Host 'Ready. Run these commands from the project root in separate terminals:'
    Write-Host '.\.venv\Scripts\python.exe -m uvicorn server.main:app --reload'
    Write-Host 'npm.cmd --prefix web run dev'
} finally { Pop-Location }
