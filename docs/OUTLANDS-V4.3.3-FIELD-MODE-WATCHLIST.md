# Outlands V4.3.3 · Field Mode Service Watchlist

[V4.3.4 adds offline history for each pinned service](OUTLANDS-V4.3.4-WATCHLIST-HISTORY.md).

Open **Field Mode → Pin services** to add configured services to your watchlist. Each pin shows the latest check outcome and, when a check has succeeded, its last successful UTC timestamp.

After the VPN reconnects, saved results stay stale until you check each service. A successful manual check updates that service’s timestamp. A failed check leaves its earlier successful timestamp in place.

## Pilot results

- On a Motorola Edge+ (2022), the Home update installed in place. Two pinned services stayed stale after VPN reconnect. One returned HTTP 200 on retry and updated its UTC timestamp. The other returned HTTP 302 and stayed stale.
- In a separate Android Cuttlefish guest, a synthetic VPN reconnect sent zero automatic requests. One service kept its previous timestamp after HTTP 503 while the other updated after HTTP 204.

The [V4.3.2 recheck notes](OUTLANDS-V4.3.2-FIELD-MODE-RECHECK.md) cover the original single-service flow.
