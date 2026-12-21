# Northstar Integration Dependency Map

**Version:** 1.0  
**Date:** December 21, 2026  
**Status:** Proposed — Pending Implementation and Validation

## 1. Purpose

Define the dependencies, interfaces, permissions, security requirements and validation criteria connecting the five security layers of the Northstar Integrated Azure Security Lab.

## 2. Integration Dependencies

| ID | Source | Destination | Data Format |
|---|---|---|---|
| DEP-001 | Azure Resource Manager | Azure SDK client | Azure resource objects |
| DEP-002 | Azure SDK client | Inventory processor | Python dictionaries |
| DEP-003 | Inventory processor | SOC investigation | Sanitized JSON/CSV |
| DEP-004 | Network inventory and NSG rules | Network validator | JSON/CSV |
| DEP-005 | Entra ID and Azure RBAC | Authorization validator | Azure API responses |
| DEP-006 | Synthetic event dataset | Telemetry processor | NDJSON |
| DEP-007 | Telemetry processor | Python analyzer | Normalized NDJSON |
| DEP-008 | Telemetry processor | KQL adapter | Normalized NDJSON |
| DEP-009 | KQL adapter | ADX detection queries | Typed KQL datatable |
| DEP-010 | Detection engines | SOC investigation | Detection findings |
| DEP-011 | SOC investigation | Incident documentation | Markdown and supporting evidence |

## 3. Permission Requirements

- The inventory collector will use a dedicated service principal with scoped read-only management-plane permissions.
- The collection identity will not receive Contributor or Owner permissions.
- The SOC Analyst's existing Azure RBAC permissions will remain unchanged.
- SOC access to sanitized inventory reports must be explicitly authorized.
- Authorization tests must execute under the identity being evaluated.
- Local scripts require access only to their necessary input and output files.
- Credentials must not be embedded in source code or committed to version control.

## 4. Security Requirements

- Protect inventory retrieval using encrypted transport.
- Minimize persistent storage of unsanitized inventory.
- Restrict access to raw inventory and temporary files.
- Sanitize inventory using an approved field allowlist and value validation.
- Preserve original source repositories and datasets.
- Validate telemetry against the established event schema.
- Normalize timestamps to UTC.
- Detect duplicate event identifiers.
- Preserve consistent asset and identity references across analytical components.
- Review all evidence before public repository publication.

## 5. Dependency Validation

| ID | Validation Method |
|---|---|
| DEP-001 | Verify authorized retrieval and denied out-of-scope access |
| DEP-002 | Verify conversion and required inventory fields |
| DEP-003 | Test sanitization and investigative usefulness |
| DEP-004 | Compare expected and observed simulated network decisions |
| DEP-005 | Compare expected and observed authorization results |
| DEP-006 | Validate schema, timestamps and event uniqueness |
| DEP-007 | Execute Python analysis against normalized events |
| DEP-008 | Verify preservation of event identifiers and values |
| DEP-009 | Execute KQL detections against converted telemetry |
| DEP-010 | Correlate findings with source events |
| DEP-011 | Verify incident conclusions against supporting evidence |

## 6. Architecture Decision

### ADR-005: Dedicated Inventory Collection Identity

A dedicated service principal is the preferred identity for local Azure inventory collection.

Rationale:

- Separation of human and workload identities.
- Scoped least-privilege permissions.
- Independent credential management.
- Preservation of existing SOC access restrictions.
- Reduced exposure of unsanitized inventory to analysts.

The identity must be reviewed and removed when no longer required.

## 7. Implementation Limitations

- The collection identity has not yet been provisioned or tested.
- Inventory retrieval does not automatically provide every resource-specific security configuration.
- Network validation is simulated rather than enforced by deployed Azure infrastructure.
- Telemetry is synthetic rather than collected from live workloads.
- KQL conversion and cross-engine compatibility require runtime validation.
- Report distribution and access enforcement remain subject to implementation decisions.
- Historical evidence does not constitute current integration validation.

No billable resources are authorized by this document.