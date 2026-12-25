# AWS Cloud SOC – Incident Reports

## Overview

This directory contains structured Security Operations Center (SOC) incident reports designed to document, investigate, analyze, and respond to suspicious activities in an AWS cloud environment.

The reports demonstrate a practical incident investigation workflow using AWS CloudTrail, Amazon GuardDuty, Amazon EventBridge, AWS Lambda, and Amazon SNS.

The scenarios cover suspicious IAM activity, S3 security configuration changes, CloudTrail logging tampering, EC2 security events, and high-severity GuardDuty findings.

**Important:** These reports are scenario-based investigation exercises. They must be updated with genuine AWS evidence and validation results before being represented as completed investigations.

## Incident Report Index

| Incident ID | Scenario | Primary Detection Source |
|---|---|---|
| INC-001 | Suspicious IAM Activity | CloudTrail |
| INC-002 | S3 Security Configuration Change | CloudTrail |
| INC-003 | CloudTrail Logging Tampering | CloudTrail |
| INC-004 | Suspicious EC2 Activity | CloudTrail |
| INC-005 | High-Severity GuardDuty Finding | GuardDuty |

## Investigation Methodology

Each report follows a structured SOC investigation process:

1. Alert identification
2. Initial triage and severity assessment
3. Evidence collection
4. Event and resource investigation
5. Impact assessment
6. MITRE ATT&CK mapping where applicable
7. Containment and remediation recommendations
8. Recovery and validation
9. Incident documentation

## Evidence Sources

The following AWS services may provide investigation evidence:

- AWS CloudTrail
- Amazon GuardDuty
- Amazon EventBridge
- AWS Lambda logs in Amazon CloudWatch
- Amazon S3 configuration and access settings
- Amazon EC2 instance and security group details
- AWS IAM users, roles, and policies

## Investigation Status

All reports initially have the status:

`Scenario Design / Pending Validation`

Update the status only after performing the corresponding activity and collecting supporting evidence.

## Security and Privacy

- Never publish real AWS credentials or access keys.
- Never expose private account identifiers.
- Replace sensitive resource identifiers with sanitized placeholders.
- Do not claim an incident is confirmed without sufficient evidence.
- Preserve investigation evidence and record its source.
