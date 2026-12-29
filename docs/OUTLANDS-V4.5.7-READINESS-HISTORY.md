# Outlands Home V4.5.7 · Readiness History

Open **Personal → Daily Setup → Daily Driver Readiness** and select **History** on a check. Each entry shows the outcome, UTC time, recorded Android build, and any notes.

A verification from an earlier Android build shows **Needs retest**. Results from before build tracking remain in History and prompt a retest. A verified result on the current build updates the status and keeps earlier results available.

In the offline Cuttlefish pilot, a synthetic earlier-build result triggered **Needs retest**. The flag and its history survived an offline reboot. A new result on the current guest build cleared the flag.

On the Motorola, the original Camera and Alerts entries and a new Camera retest reopened after reboot. **The physical iPhone hotspot reconnection check remains pending.**

[See the synthetic Cuttlefish examples](OUTLANDS-SCREENSHOTS.md#readiness-history-in-cuttlefish)
