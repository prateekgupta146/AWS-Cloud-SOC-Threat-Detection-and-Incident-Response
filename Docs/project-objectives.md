# Project Objectives and Security Requirements

## 1. Primary Objective

To design and implement an AWS-native Cloud Security Operations
environment capable of monitoring cloud activity, detecting suspicious
behavior, investigating security findings, and supporting automated
incident response.

## 2. Functional Objectives

### 2.1 Cloud Activity Monitoring

- Monitor AWS management events.
- Maintain visibility into API activity.
- Identify unexpected changes to cloud resources.
- Investigate identity-related activity.

### 2.2 Threat Detection

- Enable Amazon GuardDuty.
- Review generated security findings.
- Understand finding severity and resource information.
- Identify suspicious or potentially malicious activity.

### 2.3 Event Processing

- Configure Amazon EventBridge rules.
- Filter relevant security events.
- Route selected events to Lambda functions.
- Maintain structured event information.

### 2.4 Automated Response

- Develop event-processing Lambda functions.
- Generate investigation summaries.
- Trigger security notifications.
- Implement controlled response actions for test resources.

### 2.5 Incident Investigation

- Identify affected AWS resources.
- Review associated API activity.
- Examine timestamps and event details.
- Record indicators and investigation observations.
- Recommend containment and remediation.

## 3. Non-Functional Objectives

| Requirement | Description |
|-------------|-------------|
| Security | Follow least-privilege IAM policies |
| Reliability | Use controlled event-processing workflows |
| Scalability | Use AWS-managed event-driven services |
| Cost control | Monitor usage and avoid unnecessary services |
| Auditability | Preserve relevant investigation evidence |
| Maintainability | Keep scripts and configuration documented |

## 4. Security Requirements

- No public exposure of sensitive resources.
- No hardcoded AWS access keys.
- No unrestricted IAM permissions.
- No destructive automated actions against production assets.
- Protect SNS subscriptions and notification endpoints.
- Store evidence without exposing sensitive account information.
- Review Lambda permissions before deployment.

## 5. Success Criteria

The project will be considered successfully implemented when:

1. CloudTrail activity can be reviewed.
2. GuardDuty is enabled and its findings are accessible.
3. EventBridge can identify selected security events.
4. Lambda can process a controlled test event.
5. SNS can deliver a test security notification.
6. At least three investigation scenarios are documented.
7. Evidence and incident reports are organized in GitHub.
8. Resource cleanup and cost verification are completed.
