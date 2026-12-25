# AWS Lambda – Automated Cloud Security Response Engine

## 1. Overview

This directory contains the Python-based AWS Lambda response engine developed for the AWS Cloud SOC project.

The response engine processes Amazon GuardDuty findings delivered through Amazon EventBridge, extracts relevant security information, assigns incident priorities, generates response recommendations, and sends security notifications through Amazon SNS.

The implementation demonstrates event-driven security automation and SOC alert triage.

## 2. Architecture

GuardDuty Finding → Amazon EventBridge → AWS Lambda → Event Parser → Response Handler → Amazon SNS → SOC Analyst

## 3. Project Files

| File | Description |
|---|---|
| `lambda_function.py` | Main Lambda execution handler |
| `event_parser.py` | Extracts and validates GuardDuty finding details |
| `response_handler.py` | Assigns incident priority and recommends response |
| `notification.py` | Sends security notifications through SNS |
| `requirements.txt` | Python dependency reference |
| `sample-guardduty-event.json` | Illustrative GuardDuty test event |
| `iam-policy.json` | Restricted Lambda execution permissions |

## 4. Detection and Processing Capabilities

The response engine supports:

- GuardDuty event validation.
- Security finding extraction.
- Severity-based classification.
- Incident priority assignment.
- Structured JSON response generation.
- SNS email notification.
- Logging and exception handling.

## 5. Incident Prioritization

| Severity | Classification | Priority |
|---|---|---|
| 9.0–10.0 | Critical | P1 |
| 7.0–8.9 | High | P2 |
| 4.0–6.9 | Medium | P3 |
| Above 0–3.9 | Low | P4 |

These are project-defined triage thresholds, not a replacement for AWS GuardDuty severity definitions or organizational incident policies.

## 6. Response Safety

The initial implementation uses notification-based response and dry-run evaluation.

It does not automatically:

- Disable IAM users.
- Delete access keys.
- Terminate EC2 instances.
- Modify S3 bucket policies.
- Change production security configurations.

All containment and remediation actions require analyst authorization.

## 7. AWS Deployment Requirements

- AWS Lambda.
- Python runtime supported by AWS Lambda.
- Amazon SNS topic.
- Amazon EventBridge rule.
- Lambda execution IAM role.
- CloudWatch Logs.

Environment variable:

`SNS_TOPIC_ARN`

Value: ARN of the configured SNS topic.

## 8. Deployment Handler

Configure the Lambda handler as:

`lambda_function.lambda_handler`

Package all Python modules together in the Lambda deployment ZIP.

## 9. Testing

The sample event can be used to validate event parsing and response classification.

Before end-to-end testing, configure the Lambda execution role, SNS topic, environment variable and EventBridge integration.

Successful notification delivery must be verified using the actual AWS environment.

## 10. Future Improvements

- Enriched threat intelligence.
- Advanced finding correlation.
- Incident ticket integration.
- Controlled resource containment.
- Investigation dashboards.
- Automated incident reporting.

## 11. Disclaimer

This implementation is designed for defensive security monitoring and authorized AWS environments.

Automated containment is intentionally disabled in the initial version to prevent unintended changes to cloud resources.
