# One command on Windows: sets up everything the kit needs, then runs kit.py install.
#   powershell -ExecutionPolicy Bypass -File setup\install.ps1          # asks before each install
#   powershell -ExecutionPolicy Bypass -File setup\install.ps1 --yes    # kit.py flags pass straight through
#   powershell -ExecutionPolicy Bypass -File setup\install.ps1 --dry-run --yes   # show the plan, change nothing
# Safe to rerun: every step checks first and only does what is missing.
$ErrorActionPreference = 'Stop'
$kit = Split-Path -Parent $PSScriptRoot

function Find-Python {
    # The bare "python" on a fresh Windows is a Microsoft Store stub: test the version, not the name.
    $cands = @("$env:LOCALAPPDATA\Programs\Python\Python313\python.exe", 'python', 'py')
    foreach ($c in $cands) {
        try {
            $v = & $c --version 2>$null
            if ($v -match 'Python 3\.(1[1-9]|[2-9]\d)') { return (Get-Command $c).Source }
        } catch {}
    }
    return $null
}

$py = Find-Python
if (-not $py) {
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
        throw 'Python 3.11+ is missing and winget is not available: install Python 3.13 from python.org, then rerun.'
    }
    Write-Host 'Installing Python 3.13 with winget...'
    winget install -e --id Python.Python.3.13 --scope user --silent --accept-source-agreements --accept-package-agreements
    $py = Find-Python
    if (-not $py) { throw 'Python was installed but is not found yet: open a new terminal and rerun this script.' }
}

& $py "$kit\setup\kit.py" install @args
exit $LASTEXITCODE
