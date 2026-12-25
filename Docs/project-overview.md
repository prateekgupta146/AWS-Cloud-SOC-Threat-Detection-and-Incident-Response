# AWS Cloud SOC – Threat Detection, Investigation & Automated Response

## 1. Project Overview

AWS Cloud SOC – Threat Detection, Investigation & Automated Response is a
cloud security operations project designed to demonstrate how security
analysts monitor AWS environments, identify suspicious activities,
investigate security findings, and implement automated incident response.

The project uses AWS-native security services to establish a centralized
cloud monitoring and threat detection workflow.

Amazon GuardDuty is used to identify potentially malicious activity,
AWS CloudTrail provides visibility into AWS API activity, Amazon EventBridge
routes relevant security events, and AWS Lambda supports controlled
automated response actions.

Amazon SNS is integrated to deliver security notifications to the analyst.

The project focuses on practical Cloud SOC operations, including security
monitoring, alert triage, investigation, incident documentation, and
response automation.

## 2. Project Goals

- Establish an AWS-based security monitoring environment.
- Monitor AWS account activity using CloudTrail.
- Detect suspicious cloud behavior using Amazon GuardDuty.
- Investigate security findings and associated AWS resources.
- Configure EventBridge rules for security event routing.
- Develop Lambda functions for controlled response automation.
- Deliver security notifications using Amazon SNS.
- Maintain investigation records and supporting evidence.
- Document incident response procedures and remediation activities.

## 3. Security Operations Scope

The project covers the following Cloud SOC capabilities:

### Cloud Security Monitoring
Monitor AWS account activity and security-related events.

### Threat Detection
Identify suspicious behavior and potential threats through
Amazon GuardDuty findings and event-based detection rules.

### Alert Triage
Evaluate security findings based on severity, affected resources,
event context, and potential business impact.

### Incident Investigation
Analyze CloudTrail events, IAM activity, resource details,
and available security findings.

### Automated Response
Use EventBridge and Lambda to process selected security events
and perform predefined, controlled response actions.

### Security Reporting
Document incidents, investigation findings, response activities,
and recommended security improvements.

## 4. Technology Stack

| Technology | Purpose |
|------------|---------|
| AWS CloudTrail | AWS API activity monitoring |
| Amazon GuardDuty | Threat detection |
| AWS Security Hub | Centralized security findings (optional phase) |
| Amazon EventBridge | Event routing and automation |
| AWS Lambda | Automated response |
| Amazon SNS | Security notifications |
| Amazon S3 | Evidence and log storage |
| AWS IAM | Identity and access management |
| Python | Automation and event processing |

## 5. Practical Security Scenarios

The following scenarios will be investigated during the project:

1. Suspicious IAM API activity.
2. Unauthorized or unexpected S3 access.
3. CloudTrail logging configuration changes.
4. Suspicious EC2-related activity.
5. High-severity GuardDuty findings.
6. Security alert notification and response automation.

These scenarios will be implemented using actual AWS events,
controlled test activities, and supported service-generated findings.

## 6. Expected Outcomes

Upon completion, the project will demonstrate:

- Practical understanding of AWS security services.
- Cloud security monitoring and threat detection.
- AWS event investigation and alert triage.
- Event-driven security automation.
- Python-based Lambda response development.
- Incident documentation and evidence handling.
- Practical understanding of Cloud SOC workflows.

## 7. Project Disclaimer

This project is developed for educational and defensive cybersecurity
purposes in an authorized AWS environment.

All testing activities are performed within controlled resources
owned or explicitly authorized for testing.

Automated response actions are restricted to predefined test scenarios
and include safeguards to prevent unintended changes to production
resources.
