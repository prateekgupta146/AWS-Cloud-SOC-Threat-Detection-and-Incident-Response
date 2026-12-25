# AWS Cloud SOC – Automation Scripts

## Overview

This directory contains Python-based security automation scripts developed to support the AWS Cloud SOC project.

The scripts demonstrate how security analysts can validate GuardDuty findings, analyze AWS CloudTrail events, identify potentially suspicious IAM activity, review S3 security configuration changes, and investigate EC2-related security events.

The scripts are designed to support alert triage and security investigation workflows.

## Scripts Included

| Script | Purpose |
|---|---|
| validate_guardduty_event.py | Validates and summarizes GuardDuty findings |
| analyze_cloudtrail_events.py | Analyzes AWS CloudTrail management events |
| analyze_iam_activity.py | Identifies potentially suspicious IAM operations |
| analyze_s3_configuration_events.py | Reviews S3 security configuration changes |
| analyze_ec2_security_events.py | Identifies noteworthy EC2 security operations |
| generate_security_report.py | Generates a structured security investigation report |

## Sample Data

The sample-data directory contains fictional JSON records for testing and demonstrating the scripts.

These records are not genuine AWS security events.

## Technologies Used

- Python 3
- JSON
- AWS CloudTrail event structure
- Amazon GuardDuty finding structure
- Python standard library

## Execution

Run the scripts using Python:

```bash
python validate_guardduty_event.py ../lambda-response/sample-guardduty-event.json
