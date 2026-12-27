# Outlands V4.3.14 · Restore Safeguards

Home now saves All apps service pins and Field Mode watchlist pins in encrypted Home settings backups, along with your four favorites, workspace and service catalog.

## Before you restore

1. In **Outlands settings**, choose **Back up Home settings**. Keep the file and its passphrase separately. Casefiles and Notebook have their own backups.
2. To compare two candidates, open **Casefiles → Restore recommendations**. If Home recommends a file, open **Restore rehearsal** to check the predicted changes in memory.
3. In **Restore Home settings**, select the file and tap **Review restore**. Check the target workspace and the counts of favorites and pins that would be removed. Choose **Cancel** to leave your settings in place.
4. If you apply a change and later want your original layout back, select the backup from step 1 and review it before restoring.

## Why an empty list matters

Suppose you have two watchlist pins. Both services are configured in the incoming catalog.

| Incoming file | Expected watchlist result |
| --- | --- |
| Older backup with no pin information | Both compatible pins carry over. |
| New backup with an explicitly empty watchlist | Both pins are removed. |
| New backup containing one of the two pins | Only the selected pin remains. |

A retained service ID can point to a different address. Review incident matches separately if the catalog changed.

## Offline checks

On a Motorola, both backup formats showed the expected warnings. The tester dismissed both dialogs and verified that the saved data stayed unchanged. In a clean Cuttlefish guest, both restore and rollback cycles returned the original pin order, watchlist, favorites, workspace and incident matches. The original settings and Casefiles checksums matched after each rollback.

[How Restore Rehearsal checks incident links](OUTLANDS-V4.3.13-RESTORE-REHEARSAL.md)

[Check your backup with Verified Rollback](OUTLANDS-V4.3.15-VERIFIED-ROLLBACK.md)
