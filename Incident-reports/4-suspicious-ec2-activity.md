# INC-004: Suspicious EC2 Activity

## 1. Incident Information

| Field | Details |
|---|---|
| Incident ID | INC-004 |
| Incident Name | Suspicious EC2 Activity |
| Status | Scenario Design / Pending Validation |
| Severity | Medium - Provisional |
| Detection Source | AWS CloudTrail |
| Affected Service | Amazon EC2 |
| Investigation Type | Compute and Network Security |
| MITRE ATT&CK | T1562.007 - Disable or Modify Cloud Firewall |

## 2. Executive Summary

This scenario investigates potentially suspicious EC2-related API operations that may introduce security risks to cloud infrastructure.

Examples include unexpected security group ingress changes, instance launches, and modifications to instance attributes.

These operations may indicate unauthorized infrastructure changes, insecure network exposure, or misuse of administrative permissions.

## 3. Detection Scenario

The detection rule monitors:

- AuthorizeSecurityGroupIngress
- RevokeSecurityGroupIngress
- ModifySecurityGroupRules
- ModifyInstanceAttribute
- RunInstances

## 4. Investigation Details

### Evidence to Collect

- EC2 instance identifier
- Security group identifier
- API event name
- Event timestamp
- IAM principal
- Source IP address
- User agent
- Ingress and egress rules
- Instance configuration
- Approved change records

### Investigation Steps

1. Identify the EC2 resource involved.
2. Review the CloudTrail API event.
3. Identify the responsible principal.
4. Examine the affected security group.
5. Review newly introduced inbound or outbound rules.
6. Check whether sensitive ports were exposed.
7. Verify the source CIDR ranges.
8. Review instance launch or modification details.
9. Compare the activity with approved infrastructure changes.

## 5. Timeline

| Time | Activity |
|---|---|
| [Timestamp] | EC2 API activity detected |
| [Timestamp] | Alert generated |
| [Timestamp] | Instance or security group identified |
| [Timestamp] | Network configuration reviewed |
| [Timestamp] | Authorization status verified |
| [Timestamp] | Investigation conclusion documented |

## 6. Analysis

Potential warning signs include:

- Unexpected inbound access rules.
- Broad source CIDR ranges.
- Exposure of sensitive management services.
- Unapproved instance launches.
- Unexpected changes to instance configurations.

The presence of an EC2 API event does not establish malicious activity.

The analyst must validate the operation against approved change requests and the intended infrastructure configuration.

## 7. MITRE ATT&CK Mapping

| Technique | ID | Relevance |
|---|---|---|
| Disable or Modify Cloud Firewall | T1562.007 | Potential weakening of cloud network security controls |

Apply this mapping only when the investigated behavior supports it.

## 8. Recommended Response

If an unauthorized change is confirmed:

1. Notify the cloud security team.
2. Restrict unintended network exposure.
3. Restore approved security group rules.
4. Investigate affected instances.
5. Review related API activity.
6. Verify instance ownership and configuration.
7. Preserve relevant CloudTrail evidence.
8. Document the remediation.

## 9. Recovery and Validation

- Confirm security group rules match the approved baseline.
- Verify that unintended network exposure is removed.
- Review affected EC2 instances.
- Validate service availability after remediation.
- Monitor for repeated unauthorized changes.

## 10. Investigation Conclusion

**Current Result:** Pending AWS validation.

**Final Classification:** [True Positive / Benign Positive / False Positive / Inconclusive]

**Affected Resource:** [Sanitized EC2 or security group identifier]

**Analyst Notes:** [Add actual observations]

**Evidence References:** [Add evidence references]
