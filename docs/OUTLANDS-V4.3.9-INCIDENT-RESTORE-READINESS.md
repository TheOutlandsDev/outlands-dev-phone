# Outlands V4.3.9 · Incident Restore Readiness

Open **Casefiles → Restore casefiles**, choose an encrypted backup, then select **Review casefiles merge → Review incident readiness**.

The preview shows the Casefile, UTC failure time, and service configuration status for each open incident the merge would add. It distinguishes an exact service match, an incident that needs the original service configuration, and a legacy note with no saved service link. The preview checks configuration offline. A later service check verifies reachability.

## Pilot results

- In Cuttlefish, a synthetic backup covered an exact match, a changed address under the same service ID, and a legacy note. The preview showed the correct status for each.
- On a Motorola Edge+ (2022), an offline preview recognized the exact match and flagged the changed address. Its rows omitted service names and URLs. Canceling the preview left the saved Casefiles unchanged.

[Incident Backup & Restore](OUTLANDS-V4.3.8-INCIDENT-BACKUP-RESTORE.md)

V4.3.10 also checks whether a selected Home settings backup supplies the original services. [Paired Restore Readiness](OUTLANDS-V4.3.10-PAIRED-RESTORE-READINESS.md)
