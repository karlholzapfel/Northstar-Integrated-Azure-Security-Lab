# Telemetry Integration Validation

## Execution Date
2026-12-23

## Dataset
100 synthetic Northstar security events:
- Authentication: 40
- Network: 35
- Endpoint: 25

## Processing Validation
- Baseline records accepted: 100/100
- Negative test cases passed: 3/3
- Downstream schema compatibility: 100/100
- Unique event identifiers: 100/100
- UTC timestamp preservation: 100/100
- Obsolete network addresses: 0

## KQL Adapter Validation
- Source records: 100
- Converted rows: 100
- Projected fields: 12
- Runtime summary checks passed: 7/7
- Incident records inspected: 11/11

## KQL Detection Results

| Detection | Expected | Observed | Result |
|---|---:|---:|---|
| DET-001 | 0 | 0 | PASS |
| DET-002 | 1 | 1 | PASS |
| DET-003 | 1 | 1 | PASS |

## Python Detection Results

| Detection | Expected | Observed | Result |
|---|---:|---:|---|
| AUTH-001 | 1 | 1 | PASS |
| NET-001 | 1 | 1 | PASS |
| END-001 | 2 | 2 | PASS |

## Correlation Results
- KQL alerts: 2
- Python findings: 4
- Distinct suspicious source events: 11
- Associated identity: ns-finance01
- Associated endpoint: NFS-WS-099
- External source: 198.51.100.25
- Internal source: 10.20.4.99
- Target database: 10.20.3.4

## Limitations
- All security telemetry is synthetic.
- KQL executed using Azure Data Explorer inline data.
- No live security telemetry ingestion was performed.
- Detection validation covers the integrated baseline.
- Positive password spraying was not retested.
- KQL field-level inspection covered the incident subset.
- Cross-engine correlation was performed manually.
- Correlation does not establish causation or attribution.
- Additional synthetic workstations and identity provider
  are not deployed Azure resources.