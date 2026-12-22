# Human Identity Authorization Validation

**Project:** Northstar Integrated Azure Security Lab v1.0  
**Date:** December 22, 2026  
**Environment:** Live Microsoft Azure  
**Method:** Authenticated Azure Resource Manager GET requests  
**Validator:** `scripts/Test-NorthstarAuthorization.ps1`

## Results

| Identity | Security RG | Infrastructure RG | Finance RG | Passed |
|---|---:|---:|---:|---:|
| SOC Analyst | 200 | 403 | 403 | 3/3 |
| Security Admin | 200 | 200 | 403 | 3/3 |
| Infrastructure Admin | 403 | 200 | 403 | 3/3 |
| Finance Analyst | 403 | 403 | 200 | 3/3 |
| Auditor | 200 | 200 | 200 | 3/3 |

## Validation Summary

- Total tests: 15
- Passed: 15
- Failed: 0
- Inconclusive: 0
- Exit codes: All 0

## Evidence Integrity

The validator verified the authenticated identity, tenant and subscription before performing authorization requests.

Each identity was authenticated separately using an isolated PowerShell process context.

Results were transcribed from observed terminal output. Sensitive account identifiers have been excluded.

## Limitations

Testing establishes effective resource group read authorization. Contributor write capabilities, data-plane authorization and other Azure operations were not independently tested during this validation cycle.

**Assessment:** Live validated for tested management-plane read operations.