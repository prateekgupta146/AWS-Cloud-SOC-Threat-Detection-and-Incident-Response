# AWS Cloud SOC Detection Rules

## 1. Overview

This directory contains AWS EventBridge detection patterns
developed to identify suspicious cloud activities and security
configuration changes.

The detection rules are designed to monitor GuardDuty findings
and selected AWS CloudTrail API operations.

They support the Cloud SOC alert triage, investigation,
and automated response workflows.

## 2. Detection Rules

### 1. GuardDuty High Severity

File: guardduty-high-severity.json

Identifies GuardDuty findings with severity greater than or
equal to 7.

### 2. Suspicious IAM Activity

File: suspicious-iam-activity.json

Monitors selected IAM API operations involving access keys,
authentication settings, permission changes and role trust policies.

### 3. CloudTrail Logging Tampering

File: cloudtrail-logging-tampering.json

Monitors selected changes to CloudTrail logging and
event selector configurations.

### 4. S3 Security Configuration Changes

File: s3-security-configuration-changes.json

Monitors changes to S3 bucket policies, ACLs, public access
settings, encryption and ownership controls.

### 5. EC2 Security Events

File: ec2-security-events.json

Monitors selected EC2 instance and security group operations.

## 3. Detection Architecture

The detection workflow follows:

AWS Security Activity
        |
        v
GuardDuty / CloudTrail
        |
        v
Amazon EventBridge
        |
        v
Detection Rule Matching
        |
        v
AWS Lambda / SNS
        |
        v
SOC Analyst Investigation

## 4. Event Pattern Format

All JSON files in this directory contain EventBridge event
patterns rather than executable scripts.

They can be configured as custom event patterns within
Amazon EventBridge.

## 5. Validation

Detection patterns must be validated using representative
AWS event payloads and actual event delivery tests.

A successful pattern match does not establish that a security
incident occurred.

Each matching event requires investigation.

## 6. Detection Engineering Principles

- Specific event-source filtering.
- Relevant API operation matching.
- Severity-based finding prioritization.
- Least-privilege event-processing permissions.
- Evidence-based investigation.
- Controlled automated response.

## 7. MITRE ATT&CK

Relevant ATT&CK techniques are documented alongside individual
detection rules where applicable.

Technique mappings depend on the observed behavior and
investigation context.

## 8. Disclaimer

These detection patterns are developed for defensive security
monitoring in an authorized AWS environment.

They must be reviewed and validated before production use.
