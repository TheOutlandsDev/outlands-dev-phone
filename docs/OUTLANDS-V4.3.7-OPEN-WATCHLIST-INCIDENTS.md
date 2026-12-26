# Outlands V4.3.7 · Open Watchlist Incidents

File a failed check as open, then return to it from **Field Mode → Open watchlist incidents**, even after the original failure leaves recent history. Choose **Find recovery** to review and attach a later successful check for the original service.

The same Casefile note keeps both UTC check times and outcomes. The saved note excludes service names, URLs, and response text.

## Pilot results

- In Cuttlefish, a synthetic failure left recent history before an offline reboot. The incident stayed open, a different service's success was rejected, and a successful check from the original service resolved the same entry.
- On a Motorola Edge+ (2022), the open note reopened offline after reboot. A live check from another service was rejected. The original service's successful recheck resolved the note, leaving one Casefile entry with its original capture time and both check times.

[Watchlist Incident Follow-up](OUTLANDS-V4.3.6-WATCHLIST-INCIDENT-FOLLOWUP.md)

V4.3.8 adds restore review for open and resolved watchlist incidents. [Incident Backup & Restore](OUTLANDS-V4.3.8-INCIDENT-BACKUP-RESTORE.md)
