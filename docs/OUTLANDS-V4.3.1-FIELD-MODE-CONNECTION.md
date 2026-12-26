# Outlands V4.3.1 · Field Mode Connection Status

[V4.3.2 adds manual rechecks after a VPN reconnect](OUTLANDS-V4.3.2-FIELD-MODE-RECHECK.md).

Open **Field Mode** from Android Quick Settings. The connection card shows whether Android reports a VPN for Outlands. **Last successful service check** shows when the service returned HTTP 2xx, in UTC.

Run a check from **Service checks**. A later failure preserves the saved success. Field Mode labels results **Stale** when the phone is offline or the saved check is at least 15 minutes old. Use **Resume last Casefile** to return to your last case while offline.

## Motorola pilot

The signed Home update installed in place. A successful check recorded a UTC timestamp while the VPN was active. After an offline reboot and PIN unlock, the tile showed VPN not detected and **Stale · Offline** with the same timestamp. Field Mode reopened the same saved Casefile, and the phone’s previous connection settings were restored.

The [V4.3 Field Mode notes](OUTLANDS-V4.3-FIELD-MODE.md) cover the original tile and offline Casefile workflow.
