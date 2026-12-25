from datetime import datetime, timezone


def parse_guardduty_event(event):
    """
    Extract relevant information from an Amazon GuardDuty finding.
    """

    if not isinstance(event, dict):
        raise ValueError("Event must be a JSON object")

    detail = event.get("detail", {})

    if not isinstance(detail, dict):
        raise ValueError("Event detail must be a JSON object")

    if event.get("source") != "aws.guardduty":
        raise ValueError("Unsupported event source")

    if event.get("detail-type") != "GuardDuty Finding":
        raise ValueError("Unsupported event type")

    severity = detail.get("severity", 0)

    if not isinstance(severity, (int, float)):
        raise ValueError("Invalid finding severity")

    resource = detail.get("resource", {})

    if not isinstance(resource, dict):
        resource = {}

    finding = {
        "finding_id": detail.get("id", "Unknown"),
        "finding_type": detail.get("type", "Unknown"),
        "severity": severity,
        "severity_label": classify_severity(severity),
        "account_id": detail.get("accountId", "Unknown"),
        "region": detail.get("region", event.get("region", "Unknown")),
        "resource_type": resource.get("resourceType", "Unknown"),
        "finding_time": detail.get("createdAt", "Unknown"),
        "description": detail.get("description", "No description available"),
        "event_id": event.get("id", "Unknown"),
        "processed_at": datetime.now(timezone.utc).isoformat()
    }

    return finding


def classify_severity(severity):

    if severity >= 9:
        return "CRITICAL"

    elif severity >= 7:
        return "HIGH"

    elif severity >= 4:
        return "MEDIUM"

    elif severity > 0:
        return "LOW"

    return "INFORMATIONAL"
