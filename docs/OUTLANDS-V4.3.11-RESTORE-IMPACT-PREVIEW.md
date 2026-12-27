# Outlands V4.3.11 · Restore Impact Preview

Before restoring Home settings, check which open incidents would gain or lose a link to their original service. The comparison works offline.

1. In Home, open **Casefiles → Paired restore readiness**.
2. Choose your encrypted Casefiles and Home settings backups. Enter the passphrase for each file.
3. Tap **Preview restore impact**, then **View incident details** to review each Casefile and UTC failure time.

A service matches when both its ID and address match the incident. If a service moved, a single settings change can reconnect one incident and break the link for another.

| Match on this device | Match in the backup | Preview |
| --- | --- | --- |
| No | Yes | Gain a match |
| Yes | No | Lose a match |
| Yes | Yes | Keep a match |
| No | No | Still needs the original configuration |

Incidents without a saved service link appear separately. Preview leaves both backups and the device's saved data untouched. Use a separate service check to confirm reachability.

## Offline pilot

Cuttlefish and a Motorola Edge+ (2022) each showed one gained match and one lost match for two synthetic incidents. The details omitted service names and URLs. Saved Casefiles and Home settings were byte-identical before and after the preview. Neither pilot applied a restore.

This page documents the feature. To try it, you need a compatible Home build and your own encrypted backups.

[Previous release · Paired Restore Readiness](OUTLANDS-V4.3.10-PAIRED-RESTORE-READINESS.md)

To compare two settings backups, see [V4.3.12 Restore Recommendations](OUTLANDS-V4.3.12-RESTORE-RECOMMENDATIONS.md).
