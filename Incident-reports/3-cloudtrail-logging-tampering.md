# INC-003: CloudTrail Logging Tampering

## 1. Incident Information

| Field | Details |
|---|---|
| Incident ID | INC-003 |
| Incident Name | CloudTrail Logging Tampering |
| Status | Scenario Design / Pending Validation |
| Severity | Critical - Provisional |
| Detection Source | AWS CloudTrail |
| Affected Service | AWS CloudTrail |
| Investigation Type | Audit Logging and Visibility |
| MITRE ATT&CK | T1562.008 - Disable or Modify Cloud Logs |

## 2. Executive Summary

This scenario investigates potentially unauthorized modifications to AWS CloudTrail logging configurations.

CloudTrail provides visibility into account activity and API operations. Attempts to stop logging, delete trails, or modify event selectors may reduce security monitoring coverage.

The investigation determines whether the activity was legitimate maintenance or an attempt to weaken security visibility.

## 3. Detection Scenario

The detection rule monitors these CloudTrail API events:

- StopLogging
- DeleteTrail
- UpdateTrail
- PutEventSelectors

## 4. Investigation Details

### Evidence to Collect

- CloudTrail event name
- Event timestamp
- Trail name
- IAM principal
- Source IP address
- User agent
- Event selector configuration
- Current trail status
- Relevant configuration change records

### Investigation Steps

1. Identify the CloudTrail API event that triggered the alert.
2. Review the associated CloudTrail event record.
3. Identify the principal responsible for the operation.
4. Examine the affected trail configuration.
5. Determine whether logging was stopped or modified.
6. Review event selectors and management-event coverage.
7. Check whether the activity was part of approved maintenance.
8. Investigate related IAM and account activity.
9. Verify the availability of log delivery and stored evidence.

## 5. Timeline

| Time | Activity |
|---|---|
| [Timestamp] | CloudTrail configuration event detected |
| [Timestamp] | SOC alert generated |
| [Timestamp] | Trail configuration investigated |
| [Timestamp] | Principal identity verified |
| [Timestamp] | Logging status checked |
| [Timestamp] | Recovery recommendations documented |

## 6. Analysis

Potential warning signs include:

- Unexpected StopLogging activity.
- Deletion of an active audit trail.
- Modification of trail delivery settings.
- Unexpected reduction in event selector coverage.
- Changes performed by unfamiliar principals.

The analyst must distinguish a genuine logging configuration change from a temporary delivery problem or legitimate maintenance activity.

## 7. MITRE ATT&CK Mapping

| Technique | ID | Relevance |
|---|---|---|
| Disable or Modify Cloud Logs | T1562.008 | Potential reduction of cloud logging visibility |

## 8. Recommended Response

If unauthorized activity is confirmed:

1. Notify the incident-response team.
2. Restore required CloudTrail logging.
3. Review trail configuration and event selectors.
4. Verify log delivery destinations.
5. Restrict unauthorized administrative permissions.
6. Review related IAM and account activity.
7. Preserve available audit records.
8. Investigate potential gaps in logging coverage.

## 9. Recovery and Validation

- Verify that required trails are active.
- Confirm management-event logging coverage.
- Verify delivery to the configured destination.
- Review the integrity and availability of stored logs.
- Document any monitoring gaps.

## 10. Investigation Conclusion

**Current Result:** Pending AWS validation.

**Final Classification:** [True Positive / Benign Positive / False Positive / Inconclusive]

**Affected Trail:** [Sanitized trail name]

**Logging Status:** [Actual observed status]

**Analyst Notes:** [Add investigation observations]

**Evidence References:** [Add evidence references]
