# Outlands Home 0.47.0 · Linked Restore Review

Checklist History restore now counts the runs whose Casefiles are available, those with missing links, and those with no link. If a restored run is missing its Casefile, open the run and choose **Restore Casefiles**. After restoring the matching Casefiles backup, reopen the run and choose **Open Casefile**.

## What passed

- A clean offline Cuttlefish guest restored checklist history first. One link was missing and one run was unlinked. After the Casefiles backup was restored, the original link opened without a second history import.
- On one Motorola Edge+ (2022), an app-only upgrade retained the default launcher after reboot. Both existing run records and the Casefile link survived, along with the checked favorites, workspace, Notebook entries, and Casefiles.

The [public screenshots](OUTLANDS-SCREENSHOTS.md#linked-restore-review-in-cuttlefish) show the two local file pickers used in the history-first restore. They use synthetic backups in an offline guest.
