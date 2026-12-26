# Outlands V4.3.2 · Field Mode Recheck

[V4.3.3 tracks results separately for each pinned service](OUTLANDS-V4.3.3-FIELD-MODE-WATCHLIST.md).

Open **Field Mode** from Quick Settings. After Android reports a VPN reconnect, the last successful service check keeps its UTC timestamp and shows **Stale · Recheck required**.

Tap **Recheck service** to check the same service. If the request fails, Field Mode keeps the last successful timestamp. A successful response updates the saved timestamp and shows **Recent · Saved result**.

## Pilot results

- On a Motorola Edge+ (2022), the Home update installed in place. The saved timestamp stayed stale after the VPN reconnected. One successful manual recheck updated it.
- In a separate Android Cuttlefish guest, a simulated VPN reconnect triggered zero automatic requests. A synthetic HTTP 503 preserved the old timestamp, and a subsequent HTTP 204 replaced it.

The [V4.3.1 connection status notes](OUTLANDS-V4.3.1-FIELD-MODE-CONNECTION.md) describe the original connection card.
