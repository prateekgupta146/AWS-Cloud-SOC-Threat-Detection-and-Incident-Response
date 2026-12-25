# AWS Cloud SOC – Threat Detection, Investigation & Automated Response

A cloud security operations project focused on monitoring AWS security activity, identifying suspicious behavior, analyzing security events, and designing an alert-driven incident response workflow.

The project demonstrates how AWS-native security services and Python-based automation can support SOC operations through centralized logging, threat detection, event correlation, investigation, and analyst notifications.

> **Project status:** Architecture, documentation, detection patterns, Python utilities, and response logic prepared. Live AWS deployment and end-to-end validation are pending. Scenario-based reports and sample events are illustrative, not real security incidents.

---

## Project Objectives

- Monitor AWS account activity using AWS CloudTrail.
- Identify potential threats using Amazon GuardDuty.
- Develop event-driven detection rules with Amazon EventBridge.
- Process security findings through AWS Lambda.
- Send security alerts using Amazon SNS.
- Analyze IAM, S3, EC2, and CloudTrail security events.
- Document investigation procedures and evidence-handling practices.
- Apply MITRE ATT&CK concepts where supported by observed activity.

## Architecture

![AWS Cloud SOC Architecture](architecture/aws-cloud-soc-architecture.png)

### Incident Response Workflow

![Incident Response Workflow](architecture/incident-response-workflow.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| AWS CloudTrail | Account activity logging |
| Amazon GuardDuty | Threat detection |
| Amazon EventBridge | Event routing and detection triggers |
| AWS Lambda | Event processing and response orchestration |
| Amazon SNS | Security alert notifications |
| AWS IAM | Identity and access management |
| Amazon S3 | Evidence storage and security configuration review |
| Python | Security event analysis and automation |
| MITRE ATT&CK | Threat behavior classification |

**AWS Region:** `ap-south-1` (Mumbai)

## Repository Structure

```text
AWS-Cloud-SOC-Threat-Detection-and-Incident-Response/
│
├── README.md
├── LICENSE
│
├── docs/
│   ├── project-overview.md
│   ├── project-objectives.md
│   ├── architecture.md
│   ├── aws-services-and-tools.md
│   ├── cost-and-security-considerations.md
│   ├── implementation-roadmap.md
│   └── detection-and-response-lifecycle.md
│
├── architecture/
│   ├── README.md
│   ├── aws-cloud-soc-architecture.png
│   └── incident-response-workflow.png
│
├── detection-rules/
│   ├── README.md
│   ├── guardduty-high-severity.json
│   ├── suspicious-iam-activity.json
│   ├── cloudtrail-logging-tampering.json
│   ├── s3-security-configuration-changes.json
│   ├── ec2-security-events.json
│   └── detection-rule-reference.md
│
├── lambda-response/
│   ├── README.md
│   ├── lambda_function.py
│   ├── event_parser.py
│   ├── notification.py
│   ├── response_handler.py
│   ├── requirements.txt
│   ├── sample-guardduty-event.json
│   └── iam-policy.json
│
├── incident-reports/
│   ├── README.md
│   ├── incident-01-suspicious-iam-activity.md
│   ├── incident-02-s3-security-configuration-change.md
│   ├── incident-03-cloudtrail-logging-tampering.md
│   ├── incident-04-suspicious-ec2-activity.md
│   ├── incident-05-high-severity-guardduty-finding.md
│   └── incident-report-template.md
│
├── screenshots/
│   ├── README.md
│   ├── aws-environment/
│   ├── cloudtrail-monitoring/
│   ├── guardduty-findings/
│   ├── eventbridge-rules/
│   ├── lambda-response/
│   ├── sns-notifications/
│   └── incident-investigation/
│
├── scripts/
│   ├── README.md
│   ├── validate_guardduty_event.py
│   ├── analyze_cloudtrail_events.py
│   ├── analyze_iam_activity.py
│   ├── analyze_s3_configuration_events.py
│   ├── analyze_ec2_security_events.py
│   ├── generate_security_report.py
│   ├── sample-data/
│   └── requirements.txt
│
└── evidence/
    ├── README.md
    ├── cloudtrail/
    ├── guardduty/
    ├── iam/
    ├── s3/
    ├── ec2/
    ├── lambda/
    └── evidence-integrity/
```

## Detection Use Cases

| Use Case | AWS Source | Detection Objective |
|---|---|---|
| Suspicious IAM activity | CloudTrail | Identify potentially risky identity and permission changes |
| S3 security configuration changes | CloudTrail | Detect changes to bucket policies and public-access controls |
| CloudTrail logging tampering | CloudTrail | Identify attempts to stop or modify audit logging |
| Suspicious EC2 security activity | CloudTrail | Review instance and security-group modifications |
| High-severity threat findings | GuardDuty | Prioritize potentially serious security findings |

These rules identify events requiring investigation. An alert alone does not establish malicious activity.

## Lambda Response Workflow

The Python-based Lambda response component is designed to:

1. Receive a GuardDuty finding through EventBridge.
2. Validate and parse the incoming event.
3. Extract severity, finding type, resource, account, and region.
4. Assign an investigation priority.
5. Generate a structured security notification.
6. Publish the notification through Amazon SNS.

**Current response mode:** `DRY_RUN`

The current implementation supports event processing and analyst notification. It does not automatically isolate EC2 instances, disable IAM users, or perform other containment actions.

## Python Security Analysis Utilities

The `scripts/` directory contains utilities for:

- GuardDuty event validation.
- CloudTrail event analysis.
- IAM activity review.
- S3 security configuration analysis.
- EC2 security event analysis.
- Markdown security report generation.

The supplied sample datasets are fictional. The scripts currently analyze provided local data and do not independently retrieve live AWS events.

## Incident Investigation Scenarios

The `incident-reports/` directory documents five investigation scenarios:

1. Suspicious IAM Activity
2. S3 Security Configuration Change
3. CloudTrail Logging Tampering
4. Suspicious EC2 Activity
5. High-Severity GuardDuty Finding

Each report includes investigation objectives, relevant evidence, potential impact, recommended analyst actions, and MITRE ATT&CK context where appropriate.

These are scenario designs pending validation against actual AWS events.

## Evidence Handling

The project includes an evidence-handling procedure covering:

- Evidence identification and collection.
- UTC timestamp documentation.
- SHA-256 integrity verification.
- Evidence register maintenance.
- Sensitive information redaction.
- Secure handling of collected artifacts.

Only genuine evidence collected during implementation should be added as practical proof.

## Security and Cost Considerations

- Apply least-privilege IAM permissions.
- Avoid publishing AWS credentials, account identifiers, or sensitive logs.
- Review AWS pricing and billing before enabling paid services.
- Check GuardDuty trial eligibility and Security Hub pricing before activation.
- Use controlled test resources and clean up resources after testing.
- Do not enable expensive logging configurations without reviewing their costs.

Refer to [`docs/cost-and-security-considerations.md`](docs/cost-and-security-considerations.md).

## Learning Outcomes

This project is designed to demonstrate practical knowledge of:

- Cloud SOC monitoring concepts.
- AWS security services and logging.
- Threat detection and event-driven alerting.
- Cloud incident investigation.
- Python-based security automation.
- IAM security and least privilege.
- Evidence integrity and documentation.
- Security operations workflows.

## Future Enhancements

- Complete live AWS deployment and end-to-end validation.
- Generate controlled security events for testing.
- Validate EventBridge detection patterns against real event payloads.
- Integrate additional security findings and investigation context.
- Develop analyst-approved containment workflows.
- Add dashboards and security metrics.
- Expand MITRE ATT&CK technique mapping based on validated detections.

## Disclaimer

This repository is intended for educational and portfolio purposes. Sample events and incident scenarios are illustrative. AWS resources, live findings, notifications, and response actions must be independently deployed and validated before being described as implemented or operational.

No real AWS credentials, confidential information, or production security data should be committed to this repository.

## Author

Cybersecurity | SOC Operations | Cloud Threat Detection | Incident Response

