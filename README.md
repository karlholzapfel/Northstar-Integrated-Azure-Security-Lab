# Northstar Integrated Azure Security Lab

**Version:** 1.0
**Project:** Northstar Financial Services
**Focus:** Cloud Security | Security Engineering | Security Operations | Identity Governance

## Overview

The Northstar Integrated Azure Security Lab is an enterprise-inspired cybersecurity project integrating asset visibility, network segmentation, identity and access management, security telemetry, detection engineering and incident investigation into a coordinated security workflow.

The project combines live Microsoft Azure authorization and inventory validation with local security utilities and simulated security scenarios.

Previously developed security components were adapted and integrated rather than rebuilt independently.

## Project Objectives

- Establish visibility into Azure infrastructure.
- Protect sensitive inventory information through allowlist-based sanitization.
- Identify infrastructure configuration drift.
- Validate network segmentation policies.
- Enforce and verify scoped identity permissions.
- Process and normalize security telemetry.
- Execute KQL and Python security detections.
- Investigate correlated security events.
- Preserve reproducible security validation evidence.

## Architecture

```mermaid
flowchart TD
    A[Azure Resource Groups] --> B[Inventory Collector]
    B --> C[Inventory Sanitization]
    C --> D[Inventory Reports]
    D --> E[Drift Detection]
    F[Microsoft Entra ID and Azure RBAC] --> G[Authorization Validation]
    H[Network Inventory and NSG Policies] --> I[Network Validation]
    J[Synthetic Security Events] --> K[Telemetry Processing]
    K --> L[Normalized NDJSON]
    L --> M[KQL Adapter]
    L --> N[Python Security Analyzer]
    M --> O[Azure Data Explorer]
    O --> P[Security Findings]
    N --> P
    E --> Q[Security Assessment]
    G --> Q
    I --> Q
    P --> R[Incident Investigation]
    R --> Q
```

Components exchange structured data through defined interfaces and files. Workflow execution and incident correlation are manually coordinated.

## Security Architecture Layers

| Layer | Implementation |
|---|---|
| Asset visibility | Azure SDK, sanitized JSON and CSV inventory, snapshot comparison |
| Network security | Segmentation policy modeling, connectivity validation and regression testing |
| Identity security | Microsoft Entra ID, scoped Azure RBAC and workload identity |
| Security monitoring | JSON Schema validation, timestamp normalization and event deduplication |
| Detection and response | KQL, Python security analysis and incident investigation |

## Technologies

- Microsoft Azure
- Microsoft Entra ID
- Azure Role-Based Access Control
- Azure Data Explorer
- Kusto Query Language (KQL)
- Python
- PowerShell
- Azure SDK for Python
- JSON Schema
- JSON, NDJSON and CSV
- Git and GitHub

## Validation Results

| Validation category | Controls |
|---|---:|
| Live validated | 4 |
| Locally validated | 4 |
| Simulated | 7 |
| Total assessed | 15 |

All fifteen defined security controls have supporting validation evidence.

### Selected Results

| Component | Result |
|---|---|
| Azure inventory | Three live resource groups discovered |
| Inventory sanitization | Nine unit tests passed |
| Configuration drift | Addition, removal and modification correctly identified |
| Network policy | Six baseline connectivity tests passed |
| Network regression | Deliberately weakened policy detected |
| Human authorization | Fifteen live authorization checks passed |
| Workload authorization | Authorized reads and denied unauthorized modification verified |
| Telemetry processing | 100 valid synthetic events processed |
| Negative telemetry testing | Duplicate, invalid and malformed records rejected |
| KQL conversion | 100 records converted across 12 projected fields |
| KQL detection | Two expected alerts generated |
| Python security analysis | Four security findings generated |
| Incident investigation | Eleven associated source events correlated |

Validation results apply to the documented test scope and do not establish production readiness.

## Integrated Incident Investigation

A synthetic security incident involving a Finance Analyst account was investigated across authentication, network and endpoint telemetry.

The investigation identified:

- Repeated authentication failures followed by successful authentication.
- Denied connections targeting a database server.
- Suspicious endpoint executable activity.
- Potential account compromise and internal reconnaissance.

Competing hypotheses were evaluated, additional investigative requirements identified and proportionate containment measures recommended.

No actual compromise or live containment activity occurred.

See [Incident Investigation Report](docs/incident-investigation.md).

## Repository Structure

```text
Northstar-Integrated-Azure-Security-Lab/
├── architecture/
├── configurations/
├── detections/
├── docs/
├── evidence/
├── inventory/
├── scripts/
├── telemetry/
│   ├── analyzer/
│   ├── ingestion/
│   ├── kql/
│   └── ndjson_to_kql.py
├── tests/
├── requirements.txt
└── README.md
```

## Reproducing the Local Workflow

### 1. Environment Setup

The project was validated using Python 3.15.0 and PowerShell.

```powershell
git clone https://github.com/karlholzapfel/Northstar-Integrated-Azure-Security-Lab.git

cd Northstar-Integrated-Azure-Security-Lab

python -m venv .venv

.\.venv\Scripts\python.exe -m pip install -r requirements.txt

.\.venv\Scripts\python.exe -m pip check
```

### 2. Inventory Sanitization

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_sanitization.py" -v
```

### 3. Inventory Drift Detection

```powershell
.\.venv\Scripts\python.exe scripts/compare_inventory.py --baseline inventory/inventory.json --current tests/inventory-drift-fixture.json
```

The supplied fixture introduces one addition, one removal and one modification without changing the total resource count.

### 4. Network Policy Validation

```powershell
.\.venv\Scripts\python.exe tests/validate_nsg.py
```

This evaluates modeled inbound network policies. It does not test deployed Azure NSG enforcement.

### 5. Telemetry Processing

```powershell
.\.venv\Scripts\python.exe telemetry/ingestion/src/process_events.py
```

The supplied synthetic dataset contains 100 authentication, network and endpoint events.

### 6. KQL Conversion

```powershell
.\.venv\Scripts\python.exe telemetry/ndjson_to_kql.py
```

The adapter generates:

```text
telemetry/kql/normalized-events.kql
```

To reproduce KQL detection execution:

1. Open an accessible Azure Data Explorer query environment.
2. Paste the generated KQL dataset and table definitions.
3. Append one detection query from the detections directory.
4. Execute and inspect the results.
5. Repeat for each detection.

Expected baseline results:

| Detection | Alerts |
|---|---:|
| DET-001 Password Spraying | 0 |
| DET-002 Success After Failures | 1 |
| DET-003 Network Service Discovery | 1 |

### 7. Python Security Analysis

```powershell
Push-Location telemetry/analyzer

..\..\.venv\Scripts\python.exe -m src.main --input ../ingestion/sample-data/processed/normalized-events.ndjson

Pop-Location
```

Expected result: four security findings.

Existing JSON and Markdown analysis reports are included in the repository.

## Live Azure Validation

Live validation used three dedicated resource groups, five test users, five security groups and a dedicated inventory collection service principal.

The inventory collector used scoped Reader permissions. Human authorization tests evaluated role-based resource group access.

Live reproduction requires an authorized Azure subscription, appropriately configured test identities and resource groups, Azure PowerShell modules and securely supplied environment variables.

Credentials and tenant-specific identifiers are not included.

The local workflow does not require redeployment of the original Azure environment.

## Documentation and Evidence

- [Security Requirements](docs/requirements.md)
- [Component Inventory](docs/component-inventory.md)
- [Integrated Architecture](architecture/integrated-architecture.md)
- [Integration Dependencies](architecture/integration-dependencies.md)
- [Implementation Strategy](docs/implementation-strategy.md)
- [Security Control Validation Matrix](tests/security-control-validation-matrix.md)
- [Incident Investigation](docs/incident-investigation.md)
- [Final Security Assessment](docs/final-security-assessment.md)
- [Final Regression Results](evidence/final-regression-results.md)

## Source Projects

This project integrates capabilities developed across the following repositories:

- [Azure Security Inventory](https://github.com/karlholzapfel/Azure-Security-Inventory)
- [Azure Network Segmentation Lab](https://github.com/karlholzapfel/Azure-Network-Segmentation-Lab)
- [Azure Identity and Access Control Lab](https://github.com/karlholzapfel/Azure-Identity-Access-Control-Lab)
- [Security Log Ingestion Lab](https://github.com/karlholzapfel/Security-Log-Ingestion-Lab)
- [Security Log Analyzer](https://github.com/karlholzapfel/Security-Log-Analyzer)
- [Security Detection Engineering Lab](https://github.com/karlholzapfel/Security-Detection-Engineering-Lab)
- [Security Detection Query Library](https://github.com/karlholzapfel/Security-Detection-Query-Library) — supporting reference

## Environment Decommissioning

The temporary Azure infrastructure, test identities and workload credentials were removed following project validation.

No remaining active Northstar Azure resources or unexpected charges were reported during final verification.

See [Azure Decommissioning Evidence](evidence/azure-decommissioning.md).

## Security and Limitations

- Synthetic business and security event data.
- Limited live Azure management-plane validation.
- Simulated network enforcement.
- No continuous production telemetry ingestion.
- No production SIEM or SOAR deployment.
- No confirmed real-world security incident.
- Manual workflow orchestration.
- Limited detection scenario coverage.

The project is intended for cybersecurity education, engineering validation and professional portfolio demonstration.

## Future Development

The recommended next security investment is expanded identity and access governance, including stronger authentication controls, effective permission assessment, privileged access management and data-plane authorization validation.

Additional development opportunities include continuous asset monitoring, live network enforcement, centralized telemetry ingestion and automated security workflows.

## Author

**Karl Holzapfel**

Cybersecurity | Cloud Security | Data Security | Security Engineering

- [GitHub](https://github.com/karlholzapfel)
- [LinkedIn](https://www.linkedin.com/in/karl-holzapfel-72a7bb153)