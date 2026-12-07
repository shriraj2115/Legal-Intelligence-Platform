$ErrorActionPreference = 'Stop'
if (Test-Path -LiteralPath .env) { throw '.env already exists. Existing credentials were preserved.' }
$names = 'POSTGRES_PASSWORD', 'KEYCLOAK_ADMIN_PASSWORD', 'DEMO_ALPHA_PASSWORD', 'DEMO_BRAVO_PASSWORD'
$rng = [Security.Cryptography.RandomNumberGenerator]::Create()
try {
    $lines = foreach ($name in $names) {
        $bytes = New-Object byte[] 24
        $rng.GetBytes($bytes)
        $value = [BitConverter]::ToString($bytes).Replace('-', '').ToLowerInvariant()
        "$name=$value"
    }
    [IO.File]::WriteAllLines((Join-Path (Get-Location) '.env'), [string[]] $lines)
} finally {
    $rng.Dispose()
}
