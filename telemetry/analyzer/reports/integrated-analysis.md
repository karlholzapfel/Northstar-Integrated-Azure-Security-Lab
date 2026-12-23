# Northstar Financial Services
## Security Log Analysis Report

## Report Metadata

- **InputFile:** \.\./ingestion/sample\-data/processed/normalized\-events\.ndjson
- **InputFormat:** ndjson
- **GeneratedAt:** 2026\-12\-23T19:07:51\.558351Z

## Validation Summary

- **TotalRecords:** 100
- **ValidEvents:** 100
- **InvalidEvents:** 0
- **DuplicateEvents:** 0
- **MalformedRecords:** 0
- **EmptyRecords:** 0

## Analysis Summary

**Total Events:** 100

### Event Distribution

| Metric | Value |
|---|---:|
| Authentication | 40 |
| Network | 35 |
| Endpoint | 25 |

### Severity Distribution

| Metric | Value |
|---|---:|
| Informational | 89 |
| Low | 0 |
| Medium | 5 |
| High | 5 |
| Critical | 1 |

### Authentication Summary

| Metric | Value |
|---|---:|
| Total | 40 |
| Success | 28 |
| Failure | 12 |
| Failure\_rate | 30\.0 |

### Network Summary

| Metric | Value |
|---|---:|
| Total | 35 |
| Allowed | 26 |
| Denied | 9 |
| Denial\_rate | 25\.71 |

### Endpoint Summary

| Metric | Value |
|---|---:|
| Total | 25 |
| Allowed | 23 |
| Blocked | 1 |
| Detected | 1 |

## Security Findings

**Total Findings:** 4

### AUTH-001 - High

Potential brute-force activity

**Affected Entities:**
- Username: ns\-finance01
- SourceIP: 198\.51\.100\.25

**Supporting Event IDs:**
- AUTH\-0035
- AUTH\-0036
- AUTH\-0037
- AUTH\-0038
- AUTH\-0039

- **Start Time:** 2026-11-22T13:50:00Z
- **End Time:** 2026-11-22T13:54:00Z

### NET-001 - Medium

Repeated network connection denials

**Affected Entities:**
- SourceIP: 10\.20\.4\.99

**Supporting Event IDs:**
- NET\-0033
- NET\-0034
- NET\-0035

- **Start Time:** 2026-11-22T15:40:00Z
- **End Time:** 2026-11-22T15:42:00Z

### END-001 - High

Suspicious endpoint activity

**Affected Entities:**
- DeviceName: NFS\-WS\-099
- ProcessName: suspicious\.exe

**Supporting Event IDs:**
- END\-0024

- **Start Time:** 2026-11-22T17:00:00Z
- **End Time:** 2026-11-22T17:00:00Z

### END-001 - Critical

Suspicious endpoint activity

**Affected Entities:**
- DeviceName: NFS\-WS\-099
- ProcessName: unknown\_payload\.exe

**Supporting Event IDs:**
- END\-0025

- **Start Time:** 2026-11-22T17:01:00Z
- **End Time:** 2026-11-22T17:01:00Z

## Entity Frequency


### Username

| Entity | Count |
|---|---:|
| ns\-soc01 | 7 |
| ns\-secadmin01 | 7 |
| ns\-infra01 | 7 |
| ns\-finance01 | 18 |
| ns\-auditor01 | 6 |

### DeviceName

| Entity | Count |
|---|---:|
| NFS\-WS\-001 | 8 |
| NFS\-WS\-002 | 8 |
| NFS\-WS\-003 | 7 |
| NFS\-WS\-004 | 7 |
| NFS\-WS\-005 | 7 |
| NFS\-WS\-006 | 7 |
| NFS\-WS\-007 | 7 |
| NFS\-WS\-008 | 6 |
| NFS\-WS\-099 | 11 |

### SourceIP

| Entity | Count |
|---|---:|
| 10\.20\.4\.20 | 9 |
| 10\.20\.4\.21 | 9 |
| 10\.20\.4\.22 | 8 |
| 10\.20\.4\.23 | 8 |
| 10\.20\.4\.24 | 8 |
| 10\.20\.4\.25 | 8 |
| 10\.20\.4\.26 | 8 |
| 10\.20\.4\.27 | 8 |
| 198\.51\.100\.25 | 6 |
| 10\.20\.4\.99 | 5 |

### DestinationIP

| Entity | Count |
|---|---:|
| 10\.20\.5\.10 | 40 |
| 10\.20\.1\.4 | 32 |
| 10\.20\.3\.4 | 3 |

### ProcessName

| Entity | Count |
|---|---:|
| explorer\.exe | 23 |
| suspicious\.exe | 1 |
| unknown\_payload\.exe | 1 |