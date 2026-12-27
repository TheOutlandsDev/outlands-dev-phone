# Outlands V4.3.13 · Restore Rehearsal

A backup can preserve the **number** of incident links while changing **which incidents** have a match. Restore Rehearsal lets you check each prediction and see whether the original Home settings can be reconstructed in memory.

## Try it offline

1. Open **Casefiles → Restore recommendations**.
2. Select two encrypted Home settings backups and one encrypted Casefiles backup. Enter the passphrases and tap **Compare backups**.
3. Open **View incident details** to see which links each backup would keep, lose or gain. Potential losses appear first.
4. If one backup preserves more existing links, open **Restore rehearsal**. Check that every incident matches the preview and the original settings checksum matches.

The rehearsal uses an in-memory copy. Your saved settings and Casefiles stay in place. If the candidates tie, Home makes no recommendation.

## Example with four synthetic incidents

| Incident | Before | With the recommended backup | Result |
| --- | --- | --- | --- |
| 1 | Linked | Linked | Kept |
| 2 | Linked | Linked | Kept |
| 3 | Linked | Unlinked | Lost |
| 4 | Unlinked | Linked | Gained |

Three incidents have matches before and after. **Incident 3 loses its link** even though the total stays at three. Its Casefile remains saved. Review that loss before deciding whether to restore.

The checksum covers the return to the starting settings in memory. If it differs, check for service pins that the candidate would remove. A matching service configuration alone cannot confirm that a service is online.

## Offline verification

On a Motorola, reversing the two candidates selected the same backup both times. The rehearsal matched all four predictions, and saved Home settings, Casefiles and Notebook content retained their checksums.

In a clean Cuttlefish guest, the test applied the recommended backup to disposable data and verified the resulting links. Restoring the original settings brought the settings and Casefiles checksums back to their starting values.

[How Home ranks the two backups](OUTLANDS-V4.3.12-RESTORE-RECOMMENDATIONS.md)

[Review pin changes with Restore Safeguards](OUTLANDS-V4.3.14-RESTORE-SAFEGUARDS.md)
