# Outlands V4.3.5 · Watchlist Incident Note

Open **Field Mode → History → Create incident note**. Select a failed check and a later successful check for the same service. Choose the destination Casefile, then review and save the note.

The note keeps the two UTC timestamps and normalized results. It excludes the service name, address and response text. You can reopen it offline from the Casefile.

## Pilot results

- In Cuttlefish, a synthetic service returned success, failure and recovery. The recovery picker showed only successes after the failure. The saved note reopened after an offline reboot.
- On a Motorola Edge+ (2022), a manual recheck succeeded after the VPN reconnected. The failure and recovery reopened offline in the selected Casefile and matched the preview.

[Watchlist History](OUTLANDS-V4.3.4-WATCHLIST-HISTORY.md) explains how to review earlier attempts.

V4.3.6 adds the option to file a failure first and attach its recovery later. [Watchlist Incident Follow-up](OUTLANDS-V4.3.6-WATCHLIST-INCIDENT-FOLLOWUP.md)
