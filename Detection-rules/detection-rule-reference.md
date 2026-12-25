# AWS Cloud SOC Detection Rule Reference

## 1. Overview

This document provides a reference for the EventBridge detection
patterns developed for the AWS Cloud SOC project.

The patterns monitor selected AWS security findings and
CloudTrail API activity.

## 2. Detection Rule Inventory

| Rule ID | Detection Rule | Data Source | Priority |
|---------|----------------|-------------|----------|
| AWS-DET-001 | GuardDuty High Severity | GuardDuty | High |
| AWS-DET-002 | Suspicious IAM Activity | CloudTrail | High |
| AWS-DET-003 | CloudTrail Logging Tampering | CloudTrail | Critical |
| AWS-DET-004 | S3 Security Configuration Changes | CloudTrail | High |
| AWS-DET-005 | EC2 Security Events | CloudTrail | Medium |

Priorities represent project triage priorities, not confirmed
AWS finding severity values.

## 3. Detection Logic

### AWS-DET-001: GuardDuty High Severity

Detects GuardDuty findings with severity greater than or equal to 7.

### AWS-DET-002: Suspicious IAM Activity

Identifies selected identity and permission-related API operations.

### AWS-DET-003: CloudTrail Logging Tampering

Identifies selected changes to CloudTrail logging and configuration.

### AWS-DET-004: S3 Security Configuration Changes

Monitors changes to bucket policies, ACLs, public access controls,
encryption and ownership controls.

### AWS-DET-005: EC2 Security Events

Monitors selected EC2 instance and security group modifications.

## 4. Event Sources

| AWS Service | Event Source |
|-------------|--------------|
| GuardDuty | aws.guardduty |
| IAM | aws.iam |
| CloudTrail | aws.cloudtrail |
| S3 | aws.s3 |
| EC2 | aws.ec2 |

## 5. EventBridge Configuration Requirements

For CloudTrail API activity patterns:

- Use the default EventBridge event bus.
- Select the AWS API Call via CloudTrail event type.
- Verify that the relevant CloudTrail management events are available.
- Configure the appropriate event pattern.
- Validate the pattern with representative test events.
- Attach the intended target after validation.

For GuardDuty findings:

- Verify GuardDuty is enabled.
- Use the GuardDuty Finding event type.
- Configure the required severity filter.
- Validate event delivery.

## 6. Important Detection Limitations

These patterns identify selected API operations.

They do not independently determine whether an operation is malicious.

Legitimate administrative activities may also match the rules.

Some security scenarios require additional context, such as:

- User identity.
- Source IP address.
- Resource ownership.
- API request parameters.
- Previous resource configuration.
- Expected administrative activity.

S3 object-level activity requires appropriate CloudTrail data-event
configuration and is not covered by the bucket-configuration rule.

## 7. Validation Status

Implementation status must be updated after testing.

| Rule ID | Validation Status |
|---------|-------------------|
| AWS-DET-001 | Pending |
| AWS-DET-002 | Pending |
| AWS-DET-003 | Pending |
| AWS-DET-004 | Pending |
| AWS-DET-005 | Pending |

## 8. References

- Amazon GuardDuty EventBridge Events:
  https://docs.aws.amazon.com/eventbridge/latest/ref/events-ref-guardduty.html

- AWS CloudTrail EventBridge Events:
  https://docs.aws.amazon.com/eventbridge/latest/ref/events-ref-cloudtrail.html

- Amazon EC2 EventBridge Events:
  https://docs.aws.amazon.com/eventbridge/latest/ref/events-ref-ec2.html

- GuardDuty Findings:
  https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-format.html
