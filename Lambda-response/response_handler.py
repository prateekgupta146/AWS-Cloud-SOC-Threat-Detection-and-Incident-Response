def evaluate_response(finding):

    severity = finding.get("severity", 0)

    finding_type = finding.get("finding_type", "Unknown")

    if severity >= 9:

        priority = "P1"

        recommendation = (
            "Immediately investigate the critical security finding. "
            "Validate the affected resource and initiate authorized "
            "incident response procedures."
        )

    elif severity >= 7:

        priority = "P2"

        recommendation = (
            "Prioritize investigation of the high-severity finding. "
            "Review associated activity and verify whether the behavior "
            "was authorized."
        )

    elif severity >= 4:

        priority = "P3"

        recommendation = (
            "Review the medium-severity finding and correlate it "
            "with relevant AWS activity."
        )

    else:

        priority = "P4"

        recommendation = (
            "Record the finding and review it according to "
            "the organization's monitoring policy."
        )

    return {
        "incident_priority": priority,
        "finding_type": finding_type,
        "recommended_action": recommendation,
        "response_mode": "DRY_RUN",
        "automated_containment": False,
        "analyst_approval_required": True
    }
