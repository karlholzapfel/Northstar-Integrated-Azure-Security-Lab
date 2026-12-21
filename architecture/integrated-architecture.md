# Northstar Integrated Security Architecture

**Version:** 1.0
**Date:** December 21, 2026
**Status:** Proposed Architecture

## 1. Architecture Overview

```mermaid
flowchart TD
    subgraph AZ["Azure Environment - Logical Target"]
        IAM["Entra ID and Azure RBAC"]

        subgraph INF["Infrastructure Resource Group"]
            subgraph VNET["northstar-vnet: 10.20.0.0/16"]
                WEB["Web Subnet: 10.20.1.0/24"]
                APP["Application Subnet: 10.20.2.0/24"]
                DATA["Data Subnet: 10.20.3.0/24"]

                WEB -->|TCP 443| APP
                APP -->|TCP 1433| DATA
                WEB -.->|TCP 1433 Denied| DATA
            end
        end

        FIN["Finance Resource Group"]
        SEC["Security Resource Group"]

        IAM -->|Scoped RBAC| INF
        IAM -->|Scoped RBAC| FIN
        IAM -->|Scoped RBAC| SEC
    end

    subgraph INV["Asset Visibility"]
        SDK["Azure SDK Client"]
        INVENTORY["Inventory Processor"]
        SANITIZED["Sanitized Inventory Reports"]

        SDK --> INVENTORY
        INVENTORY --> SANITIZED
    end

    subgraph MON["Security Monitoring"]
        RAW["Synthetic Security Events"]
        PROCESS["Schema Validation and Normalization"]
        NDJSON["Authoritative Normalized NDJSON"]

        RAW --> PROCESS
        PROCESS --> NDJSON
    end

    subgraph DET["Detection and Response"]
        PYTHON["Python Log Analyzer"]
        ADAPTER["KQL Data Adapter"]
        KQL["ADX KQL Detections"]
        REPORT["Security Findings"]

        NDJSON --> PYTHON
        NDJSON --> ADAPTER
        ADAPTER --> KQL
        PYTHON --> REPORT
        KQL --> REPORT
    end

    AZ -.->|Authorized resource metadata| SDK
    SANITIZED --> SOC["SOC Investigation"]
    REPORT --> SOC
    SOC --> EVIDENCE["Incident Report and Validation Evidence"]
```

## 2. Resource Organization

| Resource Group | Responsibility |
|---|---|
| rg-northstar-infrastructure | Virtual networks, subnets and network security groups |
| rg-northstar-security | Security monitoring and detection resources |
| rg-northstar-finance | Financial applications, databases and business resources |

Resource groups establish management and authorization boundaries.
Network connectivity is governed independently.

## 3. Architecture Decisions

### ADR-001: Centralized Network Administration

The virtual network, subnets and network security groups will be
organized under the infrastructure resource group.

Rationale:
- Centralized network administration.
- Separation of administrative responsibilities.
- Consistent network security policy.
- Reduced unnecessary management permissions.

### ADR-002: Restricted SOC Visibility

Existing SOC Analyst Azure RBAC permissions will be preserved.

Sanitized inventory reports will provide relevant infrastructure
visibility without granting unrestricted management-plane access.

Additional access must follow an approved escalation process.

Report sanitization must be validated before publication or
distribution.

### ADR-003: Authoritative Telemetry Dataset

One normalized synthetic telemetry dataset will support both
Python analysis and KQL detection workflows.

Original source repositories and datasets will remain unchanged.

### ADR-004: Independent Security Boundaries

Network connectivity, Azure management-plane authorization,
application authorization and database authorization will be
treated as independent security controls.

## 4. Implementation Boundaries

This diagram represents the intended hybrid architecture.

- Azure resource inventory and authorization are candidates
  for live validation.
- Network policy will be evaluated using the existing local
  simulation utility.
- Application and database workloads are conceptual.
- Security telemetry will be synthetic.
- Python and KQL analysis will be executed against compatible
  representations of the same normalized events.
- Historical validation evidence will remain distinguishable
  from current project evidence.

No billable infrastructure is authorized by this design.