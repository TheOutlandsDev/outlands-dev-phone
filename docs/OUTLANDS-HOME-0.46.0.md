# Outlands Home 0.46.0 · Checklist History Backup

Open **Ops Kit → All checklists → Checklist backups** to back up completed runs to a passphrase-protected file or review a restore. Completion times, step counts, and optional Casefile links travel with the runs. Use the separate Casefiles backup to carry over the linked cases.

The restore review shows which runs will be added and how many duplicates it will skip.

## What passed

- A clean offline Cuttlefish guest restored one linked and one unlinked run. The Casefile link opened after the companion Casefiles backup was restored. Reimporting skipped both duplicates. A wrong passphrase was rejected.
- On one Motorola Edge+ (2022), the app-only upgrade preserved the default Home after reboot. The backup saved successfully, reimport left the run count unchanged, and the linked run opened its Casefile. The checked favorites, workspace, Notebook entries, and Casefiles matched the pre-update values.

The [public screenshots](OUTLANDS-SCREENSHOTS.md#checklist-history-backup-in-cuttlefish) show the Checklist backups entry in Ops Kit and Android's local save picker. The captures use synthetic data in an offline guest.
