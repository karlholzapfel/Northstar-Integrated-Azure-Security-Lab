# Reusable Component Inventory

**Project:** Northstar Integrated Azure Security Lab  
**Version:** 1.0  
**Review Date:** December 21, 2026

## 1. Purpose

Identify existing engineering components suitable for integration into the Northstar cloud security architecture.

Components will be reused or adapted where practical to minimize unnecessary development and preserve previously validated capabilities.

## 2. Component Inventory

| ID | Source Project | Reusable Component | Integration Strategy |
|---|---|---|---|
| CMP-001 | Azure-Security-Inventory | src/inventory.py | Adapt inventory processing and reporting |
| CMP-002 | Azure-Security-Inventory | src/azure_client.py | Connect to authorized Azure resources |
| CMP-003 | Security-Detection-Query-Library | KQL investigation queries | Reference and selectively reuse |
| CMP-004 | Azure-Network-Segmentation-Lab | configs/nsg-rules.csv | Reuse network security policy |
| CMP-005 | Azure-Network-Segmentation-Lab | test-data/network-inventory.json | Reuse synthetic network architecture |
| CMP-006 | Azure-Network-Segmentation-Lab | tests/validate_nsg.py | Reuse simulated policy validation |
| CMP-007 | Security-Log-Ingestion-Lab | schemas/event-schema.json | Reuse telemetry schema foundation |
| CMP-008 | Security-Log-Ingestion-Lab | src/process_events.py | Reuse telemetry normalization |
| CMP-009 | Security-Log-Ingestion-Lab | Synthetic security telemetry | Adapt to integrated architecture |
| CMP-010 | Security-Log-Analyzer | src/main.py and supporting modules | Execute existing analytical workflow |
| CMP-011 | Security-Detection-Engineering-Lab | KQL detection catalog | Reuse behavioral detection logic |
| CMP-012 | Security-Detection-Engineering-Lab | test-data/baseline-events.kql | Reference KQL input representation |
| CMP-013 | Azure-Identity-Access-Control-Lab | configurations/azure-rbac.md | Reuse group-based authorization model |
| CMP-014 | Azure-Identity-Access-Control-Lab | scripts/Test-NorthstarAuthorization.ps1 | Evaluate for live authorization testing |
| CMP-015 | Azure-Identity-Access-Control-Lab | SQL authorization and auditing components | Reference historical data-plane controls |

## 3. Established Network Architecture

Virtual Network: northstar-vnet

Address Space: 10.20.0.0/16

| Tier | Subnet | Workload IP | NSG |
|---|---|---|---|
| Web | 10.20.1.0/24 | 10.20.1.4 | nsg-web |
| Application | 10.20.2.0/24 | 10.20.2.4 | nsg-application |
| Data | 10.20.3.0/24 | 10.20.3.4 | nsg-data |

The existing network design will be preserved unless integration requirements justify a documented modification.

## 4. Integration Findings

### 4.1 Asset Inventory

The existing Azure SDK client provides resource retrieval and conversion functions. The main inventory application currently processes synthetic JSON input.

Live resource retrieval must be connected to the inventory workflow and independently validated.

Additional configuration details require resource-specific retrieval capabilities.

### 4.2 Network Security

The existing NSG validator evaluates synthetic inbound network policy decisions using CSV rules and JSON inventory data.

It does not establish live Azure network enforcement.

### 4.3 Telemetry Compatibility

The ingestion and analysis projects use compatible JSON schema foundations.

The telemetry processor produces normalized NDJSON containing TimeGenerated and EventTime.

The Python analyzer supports NDJSON and validates event structure, timestamps, and duplicate identifiers.

The KQL environment requires a typed tabular representation of selected event fields.

### 4.4 Network Address Alignment

Existing telemetry includes addresses outside the Week 3 network architecture.

Integrated synthetic incident records must reference identifiable Northstar assets and relevant network segments.

Original datasets must remain unchanged.

### 4.5 Identity and Authorization

The existing identity architecture defines five business roles and eight scoped Azure RBAC assignments.

Previous live Azure resources and test identities have been decommissioned.

Historical authorization evidence remains available. Any newly implemented authorization controls require independent validation.

## 5. Proposed Integration Approach

- Preserve existing network and identity architecture.
- Reuse existing inventory and security analysis utilities.
- Establish one authoritative synthetic telemetry dataset.
- Generate compatible analytical representations from the same normalized events.
- Correlate events with known network assets and business identities.
- Preserve historical evidence separately from current validation results.

## 6. Historical Validation Baseline

| Project | Documented Historical Results |
|---|---|
| Network Segmentation | 6/6 baseline simulated connectivity tests passed |
| Log Ingestion | 100/100 baseline records accepted; corrected cloud ingestion validated |
| Log Analyzer | 100 valid baseline events and four security findings |
| Detection Engineering | 36/36 functional tests passed |
| Identity and Access Control | 53/53 counted validation scenarios passed |

These results represent previous project implementations and must not be presented as newly executed Week 8 validation.

## 7. Review Limitations

Selected source files, schemas, configurations, and repository documentation were inspected during the integration design phase.

Not every source file or historical evidence artifact was independently reviewed.

Runtime compatibility, Azure authentication, dependency availability, and individual detection behavior remain subject to implementation testing.

## 8. Source Repositories

All source projects are maintained under:

https://github.com/karlholzapfel

Adapted components must retain documented source attribution and relevant dependency information.