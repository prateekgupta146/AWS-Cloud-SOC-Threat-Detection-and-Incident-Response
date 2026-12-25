# AWS Cost and Security Considerations

## 1. Purpose

This document defines the cost-management and security precautions
required before deploying the AWS Cloud SOC environment.

AWS services may incur charges depending on usage, enabled features,
data volume, storage, and regional pricing.

A free trial does not guarantee that every component of the project
will remain free.

## 2. AWS Region

Primary deployment region:

Asia Pacific (Mumbai)

Region identifier:

ap-south-1

All regional service availability and pricing must be verified
before deployment.

## 3. Cost Management

The following precautions will be followed:

- Review AWS pricing before enabling services.
- Use only the resources required for each implementation phase.
- Avoid enabling optional GuardDuty protection plans without a
  cost review.
- Monitor GuardDuty usage and estimated charges.
- Avoid unnecessary CloudTrail data-event collection.
- Monitor S3 storage and request activity.
- Review Lambda invocation and execution usage.
- Delete unused test resources after implementation.

## 4. Important Service Cost Considerations

### Amazon GuardDuty
Pay-as-you-go pricing based on analyzed events, logs, workloads,
and enabled protection features.

### AWS Security Hub
Pricing depends on the selected plan, resources and enabled
capabilities. Treat it as an optional extension.

### AWS CloudTrail
The first copy of management events delivered to S3 can be free,
but additional trails, data events, and storage can incur charges.

### Amazon EventBridge
Pricing depends on event ingestion and selected capabilities.

### AWS Lambda
Charges may depend on requests and execution duration.

### Amazon SNS
Charges may depend on notification delivery and message volume.

### Amazon S3
Storage, requests, and data transfer may incur charges.

## 5. Security Precautions

- Never upload AWS access keys or secret keys to GitHub.
- Never publish account IDs or sensitive account information.
- Use restricted IAM execution roles.
- Do not use administrator permissions for routine automation.
- Do not store real customer data in the lab.
- Protect notification endpoints and evidence files.
- Avoid destructive response actions during testing.

## 6. Automated Response Safeguards

All automated response operations must follow these rules:

1. Validate the incoming event.
2. Identify the affected resource.
3. Check the event severity and context.
4. Verify that the target is an authorized test resource.
5. Execute only explicitly approved operations.
6. Record the response result.
7. Notify the analyst.

Destructive actions must not execute automatically against
production resources.

## 7. Resource Cleanup

After practical testing:

- Review active EC2 instances.
- Review unused S3 buckets and stored artifacts.
- Review EventBridge rules.
- Review Lambda functions.
- Review SNS topics and subscriptions.
- Review CloudTrail trails.
- Review GuardDuty protection settings.
- Check AWS billing and usage dashboards.

## 8. Official Pricing References

- Amazon GuardDuty:
  https://aws.amazon.com/guardduty/pricing/

- AWS Security Hub:
  https://aws.amazon.com/security-hub/pricing/

- AWS CloudTrail:
  https://aws.amazon.com/cloudtrail/pricing/

- Amazon EventBridge:
  https://aws.amazon.com/eventbridge/pricing/

- AWS Lambda:
  https://aws.amazon.com/lambda/pricing/

- Amazon SNS:
  https://aws.amazon.com/sns/pricing/

- Amazon S3:
  https://aws.amazon.com/s3/pricing/
