# Outlands V4.3.12 · Restore Recommendations

If two Home settings backups would leave you with the same number of incident links, which one keeps more of the links you already have? Restore Recommendations answers that question offline.

1. Open **Casefiles → Restore recommendations** in a compatible version of Home.
2. Choose two encrypted Home settings backups as A and B, then select one encrypted Casefiles backup.
3. Enter each passphrase and tap **Compare backups**.
4. Open **View incident details** to review potential losses first. Each row shows the Casefile, UTC failure time and predicted result for both backups.

## Reading a recommendation

In this synthetic example, three open incidents already match their original services. A fourth has no current match.

| Backup | Kept | Lost | Gained | Total after restore |
| --- | ---: | ---: | ---: | ---: |
| A | 2 | 1 | 0 | 2 |
| B | 1 | 2 | 1 | 2 |

Home recommends **A** because it keeps two existing links. Both choices would lose at least one link. A new match counts separately, and equal numbers of preserved links produce a tie.

The preview compares service IDs and addresses. It leaves saved data untouched. Check live reachability separately before relying on a service.

## Offline checks

Cuttlefish and a Motorola Edge+ (2022) recommended the same file after the selection order was reversed. Both warned about lost links. Saved Casefiles and Home settings were byte-identical before and after review. Neither test applied a restore.

This documentation includes a synthetic example. To try it, use your own encrypted backups.

[Compare a single settings backup with the current configuration](OUTLANDS-V4.3.11-RESTORE-IMPACT-PREVIEW.md)

[Rehearse the recommended backup in memory](OUTLANDS-V4.3.13-RESTORE-REHEARSAL.md)
