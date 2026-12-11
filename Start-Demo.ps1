param([string]$PythonPath = '', [int]$Port = 8765, [switch]$CpuOnly)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not $PythonPath) {
    $runtimeCandidates = Get-ChildItem -Path 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.*/dependencies/python/python.exe' -ErrorAction SilentlyContinue | Sort-Object FullName -Descending
    foreach ($candidate in $runtimeCandidates) {
        $version = & $candidate.FullName -c 'import sys; print("%d.%d" % sys.version_info[:2])' 2>$null
        if ($version -eq '3.12') { $PythonPath = $candidate.FullName; break }
    }
}
if (-not $PythonPath) { throw 'Supply an existing Python 3.12 executable: ./Start-Demo.ps1 -PythonPath C:/path/to/python.exe' }
$demoEnvironment = if ($CpuOnly) { 'cpu' } else { 'video' }
Write-Host "Starting local $demoEnvironment demo at http://127.0.0.1:$Port; Ctrl+C stops it."
& $PythonPath scripts/run_preserved_env.py --env $demoEnvironment baselines/web_demo.py $Port
exit $LASTEXITCODE
