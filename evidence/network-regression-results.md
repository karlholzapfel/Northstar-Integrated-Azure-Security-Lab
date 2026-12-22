# Network Policy Regression Validation

**Project:** Northstar Integrated Azure Security Lab v1.0  
**Date:** December 22, 2026  
**Method:** Local network policy simulation  
**Validator:** `tests/validate_nsg.py`

## Results

| Stage | Passed | Failed | Errors | Exit Code |
|---|---:|---:|---:|---:|
| Secure baseline | 6 | 0 | 0 | 0 |
| Deliberate misconfiguration | 5 | 1 | 0 | 1 |
| Restored configuration | 6 | 0 | 0 | 0 |

## Fault Injection

The Web-to-Data TCP 1433 deny rule was temporarily changed to Allow.

Test NSG-002 detected the resulting policy violation and the validator returned a nonzero exit code.

## Remediation

The original configuration was restored. All six connectivity tests subsequently passed and the validator returned exit code 0.

## Assessment

- Regression detection: Successful
- Automated failure signaling: Successful
- Configuration restoration: Successful
- Remediation verification: Successful

Results were transcribed from observed terminal output.

## Limitations

Testing was performed against a local network policy model. No live Azure NSGs or network workloads were deployed or modified.

**Assessment:** Simulated — Pass.