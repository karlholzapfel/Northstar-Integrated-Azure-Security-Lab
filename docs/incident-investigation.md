# Northstar Financial Services — Incident Investigation Report

## 1. Incident Summary

| Attribute | Value |
|---|---|
| Incident ID | NS-INC-001 |
| Incident date | November 22, 2026 |
| Classification | Suspected account compromise, internal reconnaissance and malicious endpoint activity |
| Severity | High |
| Status | Investigation pending |
| Environment | Synthetic security exercise |
| Compromise confirmed | No |

Multiple security detections identified suspicious authentication, network and endpoint activity associated with a Finance Analyst account and workstation.

The combined findings warrant investigation and precautionary containment. Available evidence does not establish a confirmed compromise.

## 2. Associated Entities

| Entity | Identifier |
|---|---|
| User account | ns-finance01 |
| Business role | Finance Analyst |
| Workstation | NFS-WS-099 |
| External source address | 198.51.100.25 |
| Internal source address | 10.20.4.99 |
| Identity provider | 10.20.5.10 |
| Database server | northstar-db-01 |
| Database address | 10.20.3.4 |

All security events and associated workload addresses are synthetic.

## 3. Incident Timeline

All timestamps are UTC.

| Time | Activity | Source events |
|---|---|---|
| 13:50–13:54 | Five failed authentication attempts | AUTH-0035–0039 |
| 13:55 | Successful authentication | AUTH-0040 |
| 15:40–15:42 | Three denied database server connections targeting TCP ports 3389, 445 and 1433 | NET-0033–0035 |
| 17:00 | suspicious.exe detected | END-0024 |
| 17:01 | unknown_payload.exe blocked | END-0025 |

## 4. Detection Results

| Detection | Finding |
|---|---|
| DET-001 | No password spraying alert generated |
| DET-002 | Successful authentication following repeated failures |
| DET-003 | Suspected network service discovery |
| AUTH-001 | Potential brute-force authentication activity |
| NET-001 | Repeated denied network connections |
| END-001 | Two suspicious endpoint findings |

Two KQL alerts and four Python findings were correlated with eleven distinct source events.

Differences in detection counts reflect complementary detection logic rather than inconsistent source datasets.

## 5. Investigative Hypotheses

### Hypothesis A — Account Compromise

An unauthorized party obtained access to the Finance Analyst account and subsequently attempted internal reconnaissance or unauthorized resource access.

Suspicious endpoint activity could indicate malicious execution or attempted payload deployment.

### Hypothesis B — Legitimate User Activity with Unauthorized Software

A legitimate employee experienced authentication or connectivity difficulties and attempted an unauthorized software-based workaround.

Authentication and network alerts could represent benign operational activity, while the endpoint findings could indicate an independently introduced malicious file.

### Assessment

Both hypotheses remain viable pending further investigation.

Temporal proximity and shared identifiers support correlation but do not establish causation. The first detected occurrence may not represent the beginning of the activity.

## 6. Recommended Investigation

### Authentication

- Review historical successful and failed authentication attempts.
- Identify other accounts targeted by the associated source addresses.
- Investigate potential password spraying and earlier undetected activity.
- Examine MFA results, session identifiers and device information.
- Determine whether source addresses correspond to authorized organizational infrastructure.

### Network

- Review additional internal and external connections associated with the workstation.
- Identify successful connections and potential lateral movement.
- Investigate possible command-and-control communications.
- Review activity involving other accounts associated with the workstation.
- Correlate addresses with DHCP, VPN, NAT and asset records.
- Evaluate relevant indicators against threat intelligence.

### Endpoint

- Collect executable names, file hashes and process metadata.
- Investigate parent processes, execution arguments and file origins.
- Review endpoint detection and prevention outcomes.
- Perform hash-based reputation checks using approved threat intelligence services.
- Preserve forensic evidence.

## 7. Security Control Context

Live Azure authorization testing established that the Finance Analyst test identity could read the finance resource group but was denied access to the security and infrastructure resource groups.

These results establish limited management-plane authorization behavior. They do not establish database permissions, complete effective access or the authenticity of the synthetic incident.

The network segmentation model demonstrated intended restrictions between web, application and data tiers. The incident's workstation subnet was not included in that validation model.

Synthetic denied connection events do not independently prove live Azure NSG enforcement.

## 8. Recommended Containment

Subject to senior analyst approval and organizational incident response procedures:

| Action | Recommendation |
|---|---|
| Temporarily disable the affected account | Recommended |
| Revoke active authentication sessions | Recommended |
| Isolate the affected workstation through EDR | Recommended |
| Continue monitoring without containment | Not recommended |

The temporary operational impact of restricting one account and workstation is proportionate to the potential consequences of unauthorized access, malware execution or financial data exposure.

Containment should preserve investigative evidence and account for active token lifetimes and effective permissions.

No actual containment actions were performed.

## 9. Evidence References

- evidence/telemetry-integration-results.md
- evidence/human-authorization-results.md
- evidence/network-validation-results.txt
- telemetry/analyzer/reports/integrated-analysis.json
- telemetry/analyzer/reports/integrated-analysis.md
- telemetry/ingestion/sample-data/processed/normalized-events.ndjson
- inventory/network-inventory.json
- inventory/inventory.json

## 10. Limitations

- All incident telemetry is synthetic.
- Event correlation was performed manually.
- No live endpoint or authentication session was investigated.
- External threat intelligence enrichment was proposed but not performed.
- No successful database access or data exfiltration was established.
- No actual compromise, attacker attribution or causal relationship was confirmed.

## 11. Final Assessment

The integrated security workflow successfully demonstrated telemetry processing, detection, cross-source correlation, incident triage and risk-based containment recommendations.

The incident is classified as high severity and requires further investigation before a definitive conclusion can be reached.