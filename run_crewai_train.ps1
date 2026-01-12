# run_crewai_train.ps1
# Detect environment and run `crewai train -n 1` robustly.
# Usage: .\run_crewai_train.ps1 [-n <iterations>] [-Resume <string>] [-Verbose]
param(
  [int] $n = 1,
  [string] $Resume = "<test resume>",
  [switch] $Verbose
)

$ErrorActionPreference = 'Stop'
function Try-Exec($exe, $args) {
  try {
    # Accept either a string or an array for $args; ensure proper tokenization so Python
    # isn't invoked with a single space-separated argument (which can open the REPL).
    if ($null -eq $args) { $argList = @() } elseif ($args -is [string]) { $argList = $args -split ' ' } else { $argList = ,$args }
    $argText = $argList -join ' '
    Write-Host "Running: $exe $argText"
    & $exe $argList | Write-Host
    return $LASTEXITCODE
  } catch {
    Write-Host "Execution failed: $exe" -ForegroundColor Yellow
    return 2
  }
}

# 1) crewai in PATH
$cmd = Get-Command crewai -ErrorAction SilentlyContinue
if ($cmd) {
  Write-Host "Found 'crewai' in PATH: $($cmd.Source)" -ForegroundColor Green
  exit (Try-Exec $cmd.Source @("train", "-n", $n))
}

# 2) poetry venv
$poetryCmd = Get-Command poetry -ErrorAction SilentlyContinue
if ($poetryCmd) {
  try {
    $venvPath = (& poetry env info -p) -replace '\r','' -replace '\n',''
    if ($venvPath) {
      $exe = Join-Path $venvPath 'Scripts\crewai.exe'
      if (Test-Path $exe) { Write-Host "Found crewai.exe in poetry venv: $exe" -ForegroundColor Green; exit (Try-Exec $exe @("train", "-n", $n)) }
      $py = Join-Path $venvPath 'Scripts\python.exe'
      if (Test-Path $py) { Write-Host "Using poetry venv python: $py" -ForegroundColor Green; exit (Try-Exec $py @("-m", "crewai", "train", "-n", $n)) }
    }
  } catch {
    Write-Host "poetry env lookup failed: $_" -ForegroundColor Yellow
  }
}

# 3) .venv in project
$projPy = Join-Path (Get-Location) '.venv\Scripts\python.exe'
if (Test-Path $projPy) {
  Write-Host "Using project .venv python: $projPy" -ForegroundColor Green
  exit (Try-Exec $projPy @("-m", "crewai", "train", "-n", $n))
}

# 4) search poetry cache for venvs named like the project
$projName = Split-Path -Leaf (Get-Location)
$cache = Join-Path $env:USERPROFILE "AppData\Local\pypoetry\Cache\virtualenvs"
if (Test-Path $cache) {
  $cands = Get-ChildItem $cache -Directory | Where-Object { $_.Name -like "$projName*" }
  foreach ($c in $cands) {
    $py = Join-Path $c.FullName 'Scripts\python.exe'
    if (Test-Path $py) { Write-Host "Found python in poetry cache: $py" -ForegroundColor Green; exit (Try-Exec $py @("-m","crewai","train","-n",$n)) }
  }
}

# 5) project helper script
$localScript = Join-Path (Get-Location) 'run_local_train.py'
if (Test-Path $localScript) {
  Write-Host "Found project helper script: $localScript -- running with system python" -ForegroundColor Green
  exit (Try-Exec "python" @($localScript, "-n", $n, "--resume", $Resume))
}

# 6) fallback to system python
Write-Host "Falling back to system 'python -m crewai train -n $n'" -ForegroundColor Yellow
exit (Try-Exec "python" @("-m","crewai","train","-n",$n))
