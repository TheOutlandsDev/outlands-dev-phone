# Outlands V4.3.8 · Incident Backup & Restore

In **Casefiles → Restore casefiles**, choose an encrypted backup and review the merge. The review shows how many open watchlist incidents will be added and how many newer resolutions will be kept.

After restore, open **Field Mode → Open watchlist incidents** to resume an incident. A later check from the original service can resolve the same note. Importing an earlier open copy keeps the newer resolution.

## Pilot results

- A clean offline Cuttlefish guest restored an encrypted open Casefile from the previous Home release. It accepted the original service's synthetic recovery and kept one resolved note after reimporting the older backup.
- A Motorola Edge+ (2022) restored an encrypted test Casefile offline, rejected another service's live success, and accepted the original service's recovery. Reimport kept one resolved entry and preserved the existing Casefile library.

[Open Watchlist Incidents](OUTLANDS-V4.3.7-OPEN-WATCHLIST-INCIDENTS.md)

V4.3.9 adds per-incident service configuration checks to the merge preview. [Incident Restore Readiness](OUTLANDS-V4.3.9-INCIDENT-RESTORE-READINESS.md)
