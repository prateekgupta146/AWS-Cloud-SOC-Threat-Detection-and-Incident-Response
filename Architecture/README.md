# Architecture and Workflow Diagrams

This directory contains the architecture and operational workflow diagrams for the AWS Cloud SOC – Threat Detection, Investigation & Automated Response project.

## 1. AWS Cloud SOC Architecture

The architecture diagram illustrates the integration of AWS-native security services for cloud monitoring, threat detection, event processing, automated response, and security notifications.

![AWS Cloud SOC Architecture](aws-cloud-soc-architecture.png)

### Main Components

- AWS CloudTrail – Account activity monitoring.
- Amazon GuardDuty – Threat detection.
- AWS Security Hub – Centralized security findings (optional).
- Amazon EventBridge – Event routing.
- AWS Lambda – Response automation.
- Amazon SNS – Security notifications.
- Amazon S3 – Evidence and log storage.

## 2. Incident Response Workflow

The incident response workflow illustrates how security events progress from cloud monitoring to analyst investigation and incident closure.

![AWS Cloud SOC Incident Response Workflow](incident-response-workflow.png)

### Response Stages

1. Cloud Monitoring
2. Threat Detection
3. Alert Generation
4. Automated Processing
5. Security Notification
6. Analyst Investigation
7. Incident Response
8. Reporting and Recovery

## 3. Architecture Design Principles

- Least-privilege access.
- Event-driven security automation.
- Controlled incident response.
- Centralized security visibility.
- Evidence-based investigation.
- Cost-aware AWS resource deployment.

## 4. Important Note

These diagrams represent the intended project architecture and workflow. Actual service configurations, integrations, and response capabilities are documented separately based on implementation and validation results.
