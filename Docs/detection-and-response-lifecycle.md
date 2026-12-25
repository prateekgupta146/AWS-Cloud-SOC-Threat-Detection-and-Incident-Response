# Cloud SOC Detection and Incident Response Lifecycle

## 1. Overview

The Cloud SOC detection and incident response lifecycle describes
the process followed when suspicious activity is identified
within the AWS environment.

The workflow combines AWS-native detection services, event routing,
automated processing, analyst investigation, and incident reporting.

## 2. Lifecycle Stages

### Stage 1: Monitoring

AWS CloudTrail provides visibility into account management activity.

GuardDuty continuously analyzes its supported data sources
to identify suspicious behavior.

### Stage 2: Detection

Potential threats are identified through:

- GuardDuty security findings.
- Selected CloudTrail events.
- Custom EventBridge event patterns.

### Stage 3: Alert Generation

Relevant security events are routed through EventBridge.

Matching events are forwarded to the configured processing target.

### Stage 4: Automated Processing

AWS Lambda processes incoming events.

The function extracts:

- Finding ID.
- Finding type.
- Severity.
- Affected resource.
- Event timestamp.
- Relevant event details.

### Stage 5: Notification

Amazon SNS delivers a security notification to the analyst.

The notification includes relevant alert information and
the next investigation steps.

### Stage 6: Analyst Investigation

The SOC analyst:

1. Reviews the alert.
2. Validates the finding.
3. Identifies the affected resource.
4. Examines associated activity.
5. Evaluates potential impact.
6. Records evidence.
7. Determines the appropriate response.

### Stage 7: Response and Remediation

The response depends on the incident and its verified impact.

Possible actions include:

- Restricting compromised credentials.
- Reviewing and correcting IAM permissions.
- Isolating an authorized test resource.
- Restoring security logging.
- Correcting resource configuration.
- Escalating the incident for further investigation.

All changes require appropriate authorization.

### Stage 8: Reporting and Recovery

The analyst documents:

- Incident summary.
- Detection source.
- Timeline.
- Affected resources.
- Investigation findings.
- Response actions.
- Recovery status.
- Recommendations.

## 3. Lifecycle Summary

Monitoring → Detection → Alert Generation → Automated Processing
→ Notification → Analyst Investigation → Response → Reporting

## 4. Key SOC Performance Considerations

The following metrics may be recorded during testing:

- Number of security events processed.
- Number of findings reviewed.
- Alert processing time.
- Notification delivery success.
- Investigation completion status.
- Response execution success.
- False-positive observations.

Metrics must be based on actual implementation results.
