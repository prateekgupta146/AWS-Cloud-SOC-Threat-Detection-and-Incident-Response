# INC-002: S3 Security Configuration Change

## 1. Incident Information

| Field | Details |
|---|---|
| Incident ID | INC-002 |
| Incident Name | S3 Security Configuration Change |
| Status | Scenario Design / Pending Validation |
| Severity | High - Provisional |
| Detection Source | AWS CloudTrail |
| Affected Service | Amazon S3 |
| Investigation Type | Cloud Storage Security |
| MITRE ATT&CK | T1530 - Data from Cloud Storage Object |

## 2. Executive Summary

This scenario investigates potentially unauthorized changes to Amazon S3 bucket security configurations.

Changes to bucket policies, access control lists, public access block settings, encryption configurations, and ownership controls can weaken the security posture of cloud storage resources.

The investigation determines whether a configuration change was authorized and whether it exposed data or weakened existing security controls.

## 3. Detection Scenario

The detection rule monitors selected S3 configuration API events:

- PutBucketPolicy
- DeleteBucketPolicy
- PutBucketAcl
- PutPublicAccessBlock
- DeletePublicAccessBlock
- PutBucketEncryption
- DeleteBucketEncryption
- PutBucketOwnershipControls
- DeleteBucketOwnershipControls

## 4. Investigation Details

### Evidence to Collect

- Bucket name
- API event name
- Event timestamp
- IAM principal
- Source IP address
- User agent
- Previous security configuration, if available
- Current bucket policy
- Public access block configuration
- Encryption settings

### Investigation Steps

1. Identify the affected S3 bucket.
2. Review the corresponding CloudTrail event.
3. Identify the principal responsible for the configuration change.
4. Examine the previous and current bucket policies.
5. Review public access block settings.
6. Verify bucket encryption configuration.
7. Check whether the change was approved.
8. Determine whether object access or exposure actually occurred.

## 5. Timeline

| Time | Activity |
|---|---|
| [Timestamp] | S3 configuration change detected |
| [Timestamp] | EventBridge alert generated |
| [Timestamp] | Analyst identifies affected bucket |
| [Timestamp] | Bucket configuration reviewed |
| [Timestamp] | Potential exposure assessed |
| [Timestamp] | Investigation conclusion documented |

## 6. Analysis

Potential security risks include:

- Unexpected public access configuration changes.
- Removal of bucket encryption settings.
- Unauthorized modification of bucket policies.
- Weakening of access restrictions.
- Unexpected changes to ownership controls.

A configuration change does not automatically prove that data was accessed or exposed.

To establish actual object access or data exfiltration, investigate appropriate S3 data-event records and other available evidence.

## 7. MITRE ATT&CK Mapping

| Technique | ID | Relevance |
|---|---|---|
| Data from Cloud Storage Object | T1530 | Potential unauthorized access to cloud storage data |

Use this mapping only when the investigation supports the relevant behavior.

## 8. Recommended Response

If an unauthorized configuration change is confirmed:

1. Restrict unintended public access.
2. Restore approved bucket security configurations.
3. Verify encryption requirements.
4. Review bucket policies and access permissions.
5. Investigate available object-level access records.
6. Identify potentially affected data.
7. Notify the appropriate security and data owners.
8. Preserve relevant CloudTrail and configuration evidence.

## 9. Recovery and Validation

- Confirm public access restrictions are restored.
- Verify the expected bucket policy.
- Confirm encryption configuration.
- Review relevant access logs and data events.
- Record the final configuration state.

## 10. Investigation Conclusion

**Current Result:** Pending AWS validation.

**Final Classification:** [True Positive / Benign Positive / False Positive / Inconclusive]

**Affected Bucket:** [Sanitized bucket identifier]

**Analyst Notes:** [Add actual findings]

**Evidence References:** [Add evidence references]
