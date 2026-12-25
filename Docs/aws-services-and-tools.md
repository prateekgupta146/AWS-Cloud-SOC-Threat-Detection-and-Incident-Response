# AWS Services and Tools

## 1. Amazon CloudTrail

Purpose:
AWS account activity monitoring and audit logging.

Project usage:
- Review management events.
- Investigate API activity.
- Identify IAM configuration changes.
- Analyze resource modification events.
- Review suspicious administrative activity.

## 2. Amazon GuardDuty

Purpose:
Managed threat detection for AWS environments.

Project usage:
- Analyze supported account activity.
- Generate security findings.
- Review finding severity.
- Investigate affected AWS resources.
- Identify potentially malicious behavior.

## 3. AWS Security Hub

Purpose:
Centralized security findings and security posture visibility.

Project usage:
- Review supported security findings.
- Examine security posture information.
- Organize security findings.

Note:
Security Hub is an optional extension and will only be enabled
after reviewing its current pricing and account eligibility.

## 4. Amazon EventBridge

Purpose:
Event filtering, routing and automation.

Project usage:
- Create security event rules.
- Match GuardDuty findings.
- Route selected events to Lambda.
- Trigger automated workflows.

## 5. AWS Lambda

Purpose:
Serverless event processing and response automation.

Project usage:
- Parse incoming security events.
- Extract finding details.
- Categorize security alerts.
- Generate structured investigation summaries.
- Trigger approved response operations.

## 6. Amazon SNS

Purpose:
Security notifications.

Project usage:
- Create a security notification topic.
- Configure an email subscription.
- Deliver event-based SOC notifications.
- Notify the analyst about selected findings.

## 7. Amazon S3

Purpose:
Evidence and security log storage.

Project usage:
- Store selected investigation artifacts.
- Maintain project evidence.
- Organize security-related records.

## 8. AWS IAM

Purpose:
Identity and access management.

Project usage:
- Create restricted service roles.
- Apply least-privilege permissions.
- Review identity-related events.
- Secure Lambda execution permissions.

## 9. Python

Purpose:
Supporting automation and event analysis.

Project usage:
- Parse JSON security events.
- Normalize finding information.
- Generate structured investigation summaries.
- Support event-processing workflows.
