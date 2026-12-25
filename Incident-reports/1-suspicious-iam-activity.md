# INC-001: Suspicious IAM Activity

## 1. Incident Information

| Field | Details |
|---|---|
| Incident ID | INC-001 |
| Incident Name | Suspicious IAM Activity |
| Status | Scenario Design / Pending Validation |
| Severity | High - Provisional |
| Detection Source | AWS CloudTrail |
| Affected Service | AWS IAM |
| Investigation Type | Identity and Access Management |
| MITRE ATT&CK | T1098 - Account Manipulation |

## 2. Executive Summary

This scenario investigates potentially suspicious changes to AWS Identity and Access Management (IAM) resources.

Examples include the creation of unexpected access keys, modification of login profiles, attachment of privileged policies, and unauthorized changes to role permissions.

Such activities may indicate credential compromise or privilege escalation. However, legitimate administrative operations can generate the same events.

The objective is to determine whether the activity was authorized and whether it introduced an unacceptable security risk.

## 3. Detection Scenario

The detection rule monitors selected IAM API activities through AWS CloudTrail.

Example API events:

- CreateAccessKey
- CreateLoginProfile
- UpdateLoginProfile
- AttachUserPolicy
- PutUserPolicy
- AttachRolePolicy
- PutRolePolicy
- CreatePolicyVersion
- AddUserToGroup
- UpdateAssumeRolePolicy

## 4. Investigation Details

### Evidence to Collect

- Event name
- Event timestamp
- AWS account identifier
- IAM principal identity
- Source IP address
- User agent
- Target IAM resource
- Request parameters
- Associated policy changes

### Investigation Steps

1. Identify the IAM API event that triggered the alert.
2. Review the CloudTrail event history.
3. Identify the principal responsible for the activity.
4. Verify the source IP address and user agent.
5. Determine whether the action was approved.
6. Examine newly created access keys and policy attachments.
7. Compare the resulting permissions against the expected IAM configuration.
8. Review related authentication and API activity.

## 5. Timeline

| Time | Activity |
|---|---|
| [Timestamp] | IAM activity detected |
| [Timestamp] | Alert generated |
| [Timestamp] | Analyst begins investigation |
| [Timestamp] | Principal identity reviewed |
| [Timestamp] | Permission changes examined |
| [Timestamp] | Investigation conclusion documented |

Populate this timeline using actual event timestamps.

## 6. Analysis

Potential security concerns include:

- Unexpected access key creation.
- Unauthorized privilege escalation.
- Attachment of administrator-level permissions.
- Unexpected modification of trust relationships.
- IAM changes originating from unfamiliar locations.

A suspicious API event alone does not establish malicious intent.

The analyst must correlate the activity with change approvals, known administrator behavior, and other relevant events.

## 7. MITRE ATT&CK Mapping

| Technique | ID | Relevance |
|---|---|---|
| Account Manipulation | T1098 | Unauthorized account or permission changes |
| Valid Accounts | T1078 | Potential abuse of legitimate credentials |

Mappings are investigative hypotheses, not proof that an adversary used these techniques.

## 8. Recommended Response

If unauthorized activity is confirmed:

1. Notify the responsible security team.
2. Identify potentially compromised IAM credentials.
3. Revoke or deactivate affected access keys where appropriate.
4. Remove unauthorized policy attachments.
5. Review IAM permissions and trust relationships.
6. Investigate related activity across AWS services.
7. Preserve CloudTrail evidence.
8. Document remediation actions.

All changes must follow an approved incident-response process.

## 9. Recovery and Validation

- Verify that unauthorized permissions have been removed.
- Confirm that affected credentials are no longer usable.
- Review IAM configuration for additional unexpected changes.
- Monitor subsequent authentication and API activity.
- Record evidence supporting the final conclusion.

## 10. Investigation Conclusion

**Current Result:** Pending AWS validation.

**Final Classification:** [True Positive / Benign Positive / False Positive / Inconclusive]

**Analyst Notes:** [Add actual investigation observations]

**Evidence References:** [Add sanitized evidence filenames or references]
