# Northstar Financial Services
# Azure RBAC Authorization Validation
# Read-only authorization testing

param(
    [Parameter(Mandatory = $true)]
    [string]$ExpectedIdentity,

    [Parameter(Mandatory = $true)]
    [guid]$SubscriptionId,

    [Parameter(Mandatory = $true)]
    [guid]$TenantId
)

$ErrorActionPreference = "Stop"

Import-Module Az.Accounts
Import-Module Az.Resources

$context = Get-AzContext

if (-not $context) {
    throw "No authenticated Azure context."
}

if ($context.Account.Id -ne $ExpectedIdentity.Trim()) {
    throw "Identity mismatch."
}

if ($context.Subscription.Id -ne $SubscriptionId.ToString()) {
    throw "Subscription mismatch."
}

if ($context.Tenant.Id -ne $TenantId.ToString()) {
    throw "Tenant mismatch."
}

$role = ($ExpectedIdentity.Trim() -split "@")[0]

$matrix = @{
    "ns-soc01"      = @(200, 403, 403)
    "ns-secadmin01" = @(200, 200, 403)
    "ns-infra01"    = @(403, 200, 403)
    "ns-finance01"  = @(403, 403, 200)
    "ns-auditor01"  = @(200, 200, 200)
}

if (-not $matrix.ContainsKey($role)) {
    throw "Unrecognized Northstar test identity."
}

$resourceGroups = @(
    "rg-northstar-security"
    "rg-northstar-infrastructure"
    "rg-northstar-finance"
)

$passed = 0
$failed = 0
$inconclusive = 0

Write-Host "`nNORTHSTAR AUTHORIZATION VALIDATION" -ForegroundColor Cyan
Write-Host "Test identity: $role"

for ($i = 0; $i -lt $resourceGroups.Count; $i++) {

    $name = $resourceGroups[$i]
    $expected = $matrix[$role][$i]
    $path = "/subscriptions/$SubscriptionId/resourcegroups/${name}?api-version=2021-04-01"

    try {
        $response = Invoke-AzRestMethod -Path $path -Method GET
        $actual = [int]$response.StatusCode

        if ($actual -notin @(200, 403)) {
            Write-Host "INCONCLUSIVE | $name | HTTP $actual" -ForegroundColor Yellow
            $inconclusive++
        }
        elseif ($actual -eq $expected) {
            Write-Host "PASS | $name | HTTP $actual" -ForegroundColor Green
            $passed++
        }
        else {
            Write-Host "FAIL | $name | Expected $expected | Actual $actual" -ForegroundColor Red
            $failed++
        }
    }
    catch {
        Write-Host "INCONCLUSIVE | $name | Request error" -ForegroundColor Yellow
        $inconclusive++
    }
}

Write-Host "`nVALIDATION SUMMARY" -ForegroundColor Cyan
Write-Host "Passed:       $passed" -ForegroundColor Green
Write-Host "Failed:       $failed" -ForegroundColor Red
Write-Host "Inconclusive: $inconclusive" -ForegroundColor Yellow

if ($failed -gt 0 -or $inconclusive -gt 0) {
    exit 1
}

exit 0