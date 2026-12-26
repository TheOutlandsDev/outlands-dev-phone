# Outlands V4.3 · Field Mode

[V4.3.1 adds VPN state and a saved UTC service check](OUTLANDS-V4.3.1-FIELD-MODE-CONNECTION.md).

Open **Field Mode** from Android Quick Settings to check connectivity, resume a Casefile, or open Grafana, checklists, and service checks. The last Casefile can reopen while the phone is offline. The built-in synthetic Outlands alert shows a generic message on the lock screen and opens its details after unlock.

## What passed

- On a Motorola Edge+ (2022), V4.3 and its Google apps add-on installed through Recovery. Android booted with the updated Home, the Quick Settings tile opened after PIN unlock, and Field Mode reopened the same saved Casefile offline.
- In a separate Android Cuttlefish guest, the visible tile and Casefile resume passed after two offline reboots. The Casefiles store matched its original checksum.
- The USB pilot checked encrypted backups and the pre-update snapshot state. A separately signed, newer V4.2 return package passed PC verification.

The [gallery](OUTLANDS-SCREENSHOTS.md#field-mode-in-cuttlefish) shows Quick Settings and a redacted synthetic alert from a disposable guest.
