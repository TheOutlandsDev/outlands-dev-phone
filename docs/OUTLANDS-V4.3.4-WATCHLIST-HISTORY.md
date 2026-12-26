# Outlands V4.3.4 · Watchlist History

Open **Field Mode** and tap **History** beside a pinned service. The dialog shows that service’s last successful check and up to 20 recent manual attempts, with UTC timestamps and outcomes. History is available offline. Older saved last-success times carry over when Home is updated.

## Pilot results

- After an offline reboot on a Motorola Edge+ (2022), two configured services retained their separate successful UTC timestamps. A third retained its failed attempt and an empty last-success field.
- In a separate Cuttlefish guest, one synthetic service recorded a success, failure, and recovery. The other recorded a success followed by a failure. Both histories and last-success timestamps matched after an offline reboot.

Use [Watchlist Incident Note](OUTLANDS-V4.3.5-WATCHLIST-INCIDENT-NOTE.md) to file a failed check and its recovery.

The [V4.3.3 Service Watchlist notes](OUTLANDS-V4.3.3-FIELD-MODE-WATCHLIST.md) describe pinning and manual rechecks.
