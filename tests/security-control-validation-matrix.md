# Northstar Security Control Validation Matrix

**Version:** 1.0  
**Date:** December 21, 2026  
**Status:** Initial Validation Plan

## 1. Purpose

Establish measurable acceptance criteria and evidence requirements for the five security layers of the Northstar Integrated Azure Security Lab.

## 2. Validation Classifications

| Status | Definition |
|---|---|
| Live validated | Successfully tested against live infrastructure |
| Locally validated | Successfully tested through local execution |
| Configuration reviewed | Configuration inspected without runtime enforcement testing |
| Historical evidence reviewed | Supported by previous project evidence |
| Simulated | Successfully evaluated against a modeled environment |
| Not tested | Validation remains outstanding |
| Failed | Observed behavior violates expected behavior |

## 3. Security Control Matrix

### Layer 1 — Asset Visibility

| Control ID | Requirement | Test Procedure | Expected Result |
|---|---|---|---|
| CTL-001 | SR-015 | Process inventory containing synthetic sensitive fields and values | Restricted information excluded; approved information retained |
| CTL-006 | SR-001 | Retrieve and validate authorized Azure resource metadata | Expected resources and required attributes returned |
| CTL-007 | SR-002 | Generate and compare inventory snapshots | Resource differences correctly identified |

### Layer 2 — Network Segmentation

| Control ID | Requirement | Test Procedure | Expected Result |
|---|---|---|---|
| CTL-002 | SR-003, SR-004 | Simulate Web-to-Data TCP 1433 traffic | Denied |
| CTL-008 | SR-004 | Simulate Web-to-Application TCP 443 traffic | Permitted |
| CTL-009 | SR-004 | Simulate Application-to-Data TCP 1433 traffic | Permitted |

### Layer 3 — Identity and Access

| Control ID | Requirement | Test Procedure | Expected Result |
|---|---|---|---|
| CTL-003 | SR-005, SR-006 | Finance Analyst requests infrastructure resource group metadata | HTTP 403 |
| CTL-010 | SR-005 | Finance Analyst requests finance resource group metadata | HTTP 200 |
| CTL-011 | SR-006 | Evaluate inventory collection identity permissions | Authorized reads succeed; unauthorized operations denied |

### Layer 4 — Security Monitoring

| Control ID | Requirement | Test Procedure | Expected Result |
|---|---|---|---|
| CTL-004 | SR-009 | Process events containing duplicate EventIds | Duplicate records excluded and accounted for |
| CTL-012 | SR-008, SR-009 | Process valid and malformed security events | Valid events accepted; malformed events rejected |
| CTL-013 | SR-009 | Compare normalized NDJSON with KQL representation | Required event identifiers, timestamps and values preserved |

### Layer 5 — Detection and Response

| Control ID | Requirement | Test Procedure | Expected Result |
|---|---|---|---|
| CTL-005 | SR-010 | Analyze repeated authentication failures followed by successful authentication | Expected detection generated |
| CTL-014 | SR-010 | Analyze suspicious network service discovery activity | Expected network detection generated |
| CTL-015 | SR-011, SR-012 | Correlate Python and KQL findings with source telemetry and asset inventory | Findings traceable to relevant events, identities and assets |

## 4. Security Control Validation Register

| Control ID | Observed Result | Evidence | Status |
|---|---|---|---|
| CTL-001 | Approved metadata retained; unauthorized fields and tag values excluded. 9/9 tests passed. | vidence/sanitization-results.txt | Locally validated |
| CTL-002 | Web-to-Data TCP 1433 denied. Deliberate misconfiguration detected and remediation verified. | evidence/network-regression-results.md | Simulated |
| CTL-003 | Finance Analyst denied Infrastructure RG access. HTTP 403. | evidence/human-authorization-results.md | Live validated |
| CTL-004 | Duplicate record correctly rejected; 100 legitimate events retained. | evidence/telemetry-negative-test.json | Locally validated |
| CTL-005 | DET-002 generated one expected authentication alert. | evidence/telemetry-integration-results.md | Simulated |
| CTL-006 | Three Azure resource groups and approved metadata successfully retrieved. Populated child resource discovery remains untested. | inventory/inventory.json, inventory/inventory.csv | Live validated — limited scope |
| CTL-007 | Identical snapshots produced no changes. Synthetic drift fixture correctly identified one addition, one removal and one modification despite identical resource counts. | evidence/inventory-unchanged-results.json; evidence/inventory-drift-results.json | Locally validated |
| CTL-008 | Web-to-Application TCP 443 permitted by local policy model. | evidence/network-validation-results.txt | Simulated |
| CTL-009 | Application-to-Data TCP 1433 permitted by local policy model. | evidence/network-validation-results.txt | Simulated |
| CTL-010 | Finance Analyst permitted Finance RG access. HTTP 200. | evidence/human-authorization-results.md | Live validated |
| CTL-011 | Collector successfully retrieved three resource groups. Unauthorized Security RG tag modification denied. Out-of-scope reads and other write operations remain untested. | evidence/collector-authorization-results.txt, inventory/inventory.json | Live validated — limited scope |
| CTL-012 | 100 valid records accepted; invalid and malformed records correctly rejected. | evidence/telemetry-negative-test.json | Locally validated |
| CTL-013 | 100 records converted; seven KQL runtime checks passed; 11 incident records inspected. | evidence/telemetry-integration-results.md | Simulated |
| CTL-014 | DET-003 generated one expected network discovery alert. | evidence/telemetry-integration-results.md | Simulated |
| CTL-015 | Two KQL alerts and four Python findings manually correlated with 11 synthetic source events. | evidence/telemetry-integration-results.md | Simulated |

## 5. Evidence Requirements

Retain applicable evidence for each executed test:

- Test inputs and configuration references.
- Expected and observed results.
- Sanitized command output.
- API response status codes.
- Python-generated reports.
- KQL queries and query results.
- Screenshots where appropriate.
- Execution timestamps.
- Identified limitations and remediation actions.

Evidence must be sufficient to reproduce or independently assess the reported result.

## 6. Validation Rules

- Perform positive and negative testing where applicable.
- Verify detection findings against the underlying source events.
- Include benign test cases to evaluate false-positive behavior.
- Do not treat configuration review as proof of runtime enforcement.
- Do not represent simulated network decisions as live Azure enforcement.
- Do not represent synthetic telemetry as live security monitoring.
- Do not treat historical evidence as current integration validation.
- Record failed tests and remediation rather than concealing unsuccessful results.
- Sanitize all evidence before public repository publication.

## 7. Scope Limitations

Live Azure validation remains subject to resource availability, permissions and approved implementation scope.

Application and database workloads are conceptual.

The network policy validator evaluates a simplified local model rather than deployed Azure network enforcement.

The final project assessment will identify any security requirements that remain partially validated or untested.