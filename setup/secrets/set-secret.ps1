# Store one secret as a Windows USER environment variable, typed by YOU (hidden input), then validate it.
#   powershell -ExecutionPolicy Bypass -File setup\secrets\set-secret.ps1 -Name ELEVENLABS_API_KEY
#   powershell -ExecutionPolicy Bypass -File setup\secrets\set-secret.ps1 -Name PEXELS_API_KEY -Remove
# Names: the "secrets" list in setup\manifest.json. The value never appears on a command line, in a file
# or in a log. Programs started afterwards (restart the Claude app) see it.
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('ELEVENLABS_API_KEY', 'SMITHSONIAN_API_KEY', 'PEXELS_API_KEY', 'PIXABAY_API_KEY', 'FREESOUND_API_KEY', 'HF_TOKEN')]
    [string]$Name,
    [switch]$Remove
)
$ErrorActionPreference = 'Stop'
$kit = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)

if ($Remove) {
    [Environment]::SetEnvironmentVariable($Name, $null, 'User')
    Write-Host "$Name removed. Restart the Claude app so it forgets it."
    exit 0
}

Write-Host "Paste the value for $Name and press Enter (nothing is shown):"
$secure = Read-Host -AsSecureString
$bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
try {
    $plain = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr).Trim()
    if (-not $plain) { throw 'Empty value: nothing saved.' }
    [Environment]::SetEnvironmentVariable($Name, $plain, 'User')   # registry + broadcast
} finally {
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
    Remove-Variable plain -ErrorAction SilentlyContinue
}
Write-Host 'Saved. Checking it...'
python "$kit\setup\kit.py" secrets check $Name
Write-Host 'Restart the Claude app so it sees the new value.'
