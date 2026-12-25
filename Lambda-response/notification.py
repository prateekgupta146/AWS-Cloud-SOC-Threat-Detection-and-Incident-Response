import json
import os
import boto3


def send_security_notification(finding, response):

    topic_arn = os.environ.get("SNS_TOPIC_ARN")

    if not topic_arn:
        raise ValueError("SNS_TOPIC_ARN environment variable is missing")

    sns = boto3.client("sns")

    subject = (
        f"AWS SOC ALERT - {finding['severity_label']} "
        f"- {response['incident_priority']}"
    )

    message = {
        "alert_title": "AWS Cloud SOC Security Alert",
        "finding_id": finding["finding_id"],
        "finding_type": finding["finding_type"],
        "severity": finding["severity"],
        "severity_label": finding["severity_label"],
        "incident_priority": response["incident_priority"],
        "account_id": finding["account_id"],
        "region": finding["region"],
        "resource_type": finding["resource_type"],
        "description": finding["description"],
        "recommended_action": response["recommended_action"],
        "response_mode": response["response_mode"],
        "automated_containment": response["automated_containment"],
        "analyst_approval_required": response["analyst_approval_required"]
    }

    result = sns.publish(
        TopicArn=topic_arn,
        Subject=subject[:100],
        Message=json.dumps(message, indent=4)
    )

    return {
        "notification_status": "SENT",
        "message_id": result.get("MessageId")
    }
