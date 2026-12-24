# Outlands Home 0.44.0 · Checklist History

Ops Kit can now save a completed checklist run with its UTC completion time. Choose an existing Casefile to link it, or save without a link. Each checklist has its own history so you can start the next run and still open previous ones.

Open **Outlands Control Center → Ops Kit**, choose a checklist, and mark its steps. Use **Save completed run** to record the result. Open **Checklist history** to review saved runs and follow a linked Casefile.

## What passed

- An offline Cuttlefish pilot saved two runs of the same checklist, one linked and one unlinked. After reboot, both entries matched and the next run kept independent progress.
- During an app-only pilot on one Motorola Edge+ (2022), both saved runs and an existing Casefile link worked after reboot. Home remained the default launcher, and the checked favorites, workspace, Notebook entries, and Casefiles matched their pre-update values.

The [public screenshots](OUTLANDS-SCREENSHOTS.md#checklist-history-in-cuttlefish) show the checklist ready to save and a new run started after an offline reboot. Both use built-in checklist labels and synthetic progress in Cuttlefish.
