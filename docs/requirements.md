# Northstar Integrated Azure Security Lab

## Business and Security Requirements

**Version:** 1.0  
**Organization:** Northstar Financial Services  
**Date:** December 21, 2026

## 1. Business Context

Northstar Financial Services requires an integrated cloud security architecture that protects organizational infrastructure, identities, and sensitive information while supporting security monitoring and incident investigation.

The environment must demonstrate how independent security controls operate together to provide defense in depth.

## 2. Business Requirements

| ID | Requirement |
|---|---|
| BR-001 | Maintain visibility of organizational cloud resources. |
| BR-002 | Protect sensitive financial and organizational information. |
| BR-003 | Restrict access according to business responsibilities. |
| BR-004 | Support security monitoring and incident investigation. |
| BR-005 | Maintain evidence of security control effectiveness. |
| BR-006 | Minimize infrastructure and operational costs. |
| BR-007 | Reuse previously developed engineering capabilities. |

## 3. Security Requirements

| ID | Domain | Requirement |
|---|---|---|
| SR-001 | Asset Visibility | Identify resources and relevant security configurations. |
| SR-002 | Asset Visibility | Preserve inventory snapshots to support configuration comparison. |
| SR-003 | Network Security | Separate web, application, and data workloads. |
| SR-004 | Network Security | Restrict unauthorized communication between network segments. |
| SR-005 | Identity | Associate permissions with defined business responsibilities. |
| SR-006 | Authorization | Enforce least privilege through scoped permissions. |
| SR-007 | Authorization | Distinguish management-plane and data-plane access. |
| SR-008 | Monitoring | Collect representative authentication, network, and endpoint telemetry. |
| SR-009 | Data Integrity | Validate event schemas, timestamps, and unique identifiers. |
| SR-010 | Detection | Identify suspicious authentication and network activity. |
| SR-011 | Automation | Integrate Python-based security analysis and reporting. |
| SR-012 | Investigation | Correlate security events with relevant identities and resources. |
| SR-013 | Validation | Document expected and observed security control behavior. |
| SR-014 | Evidence | Distinguish live, local, historical, and simulated results. |
| SR-015 | Confidentiality | Protect credentials and sanitize published evidence. |

## 4. Business Roles

- Security Administrator
- SOC Analyst
- Infrastructure Administrator
- Finance Analyst
- Auditor

Permissions will be derived from the previously developed Northstar identity and access-control model.

## 5. Defense-in-Depth Strategy

The architecture will incorporate five complementary security layers:

1. Asset visibility.
2. Network security.
3. Identity and authorization.
4. Security monitoring.
5. Detection and response.

Network controls determine permitted communication paths. Identity and authorization controls determine permitted operations. Monitoring and detection capabilities provide visibility into observed activity and support investigation.

Failure or compromise of one security control must not automatically imply unrestricted access to protected resources.

## 6. Implementation Constraints

- Reuse existing engineering components where practical.
- Use synthetic business and security data.
- Preserve existing administrative access.
- Avoid unnecessary internet-facing resources.
- Obtain approval before provisioning billable infrastructure.
- Document implementation and validation limitations.
- Remove temporary cloud resources after preserving evidence.
- Complete the project within the four-day engineering assignment.

## 7. Acceptance Criteria

The integrated environment must demonstrate meaningful relationships between infrastructure visibility, network security, authorization, telemetry processing, detection, and automated analysis.

At least one reproducible telemetry analysis workflow and one integrated security investigation must be executed and documented.

Security control effectiveness must be supported by evidence rather than inferred solely from configuration.