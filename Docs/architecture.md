# AWS Cloud SOC Architecture

## 1. Architecture Overview

The proposed architecture integrates AWS-native security services
to create an event-driven cloud monitoring and response workflow.

AWS CloudTrail provides visibility into account activity, while
Amazon GuardDuty analyzes supported activity to identify potential
threats.

GuardDuty findings are published to Amazon EventBridge, which
evaluates incoming events against configured rules.

Matching events are forwarded to AWS Lambda for processing.

Lambda performs predefined response operations and can publish
security notifications through Amazon SNS.

## 2. Architecture Components

### AWS CloudTrail
Records AWS API activity and provides an audit trail of actions
performed within the AWS account.

### Amazon GuardDuty
Continuously analyzes supported data sources and generates
security findings when potentially malicious activity is identified.

### AWS Security Hub
An optional centralized security findings and posture management
component for the extended implementation.

### Amazon EventBridge
Receives security events and routes matching events to configured
targets.

### AWS Lambda
Processes security events and executes approved response logic.

### Amazon SNS
Delivers security alerts and investigation notifications.

### Amazon S3
Stores selected evidence and project log artifacts.

## 3. Event Processing Workflow

1. AWS activity occurs within the monitored environment.
2. CloudTrail records relevant management events.
3. GuardDuty analyzes supported activity.
4. A security finding is generated when suspicious behavior is detected.
5. GuardDuty publishes the finding to EventBridge.
6. EventBridge evaluates the event against configured rules.
7. Matching events invoke the Lambda function.
8. Lambda processes the event and prepares a response.
9. SNS delivers the security notification.
10. The analyst reviews the finding and documents the investigation.

## 4. Security Design

The architecture follows these principles:

- Least-privilege IAM permissions.
- Event-driven automation.
- Controlled response execution.
- Centralized security visibility.
- Auditable investigation records.
- Cost-aware service configuration.

## 5. Architecture Diagram

The visual architecture diagram is maintained in:

architecture/aws-cloud-soc-architecture.png
