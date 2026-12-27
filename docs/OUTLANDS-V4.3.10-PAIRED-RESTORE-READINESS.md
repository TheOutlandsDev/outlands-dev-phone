# Outlands V4.3.10 · Paired Restore Readiness

Open **Casefiles → Paired restore readiness** and choose an encrypted Casefiles backup and an encrypted Home settings backup. Enter both passphrases and select **Preview service matches**.

The preview shows whether the settings backup contains the original configuration for each open incident. **View incident details** shows the Casefile, UTC failure time, and configuration status. You can swap the settings backup while keeping the Casefiles backup selected.

## Pilot results

- In offline Cuttlefish, the original-address settings backup matched the incident. A changed address under the same service ID needed the original configuration.
- On a Motorola Edge+ (2022), the two offline previews agreed with Cuttlefish. The saved Casefiles and Home settings were byte-identical before and after both previews.

[Incident Restore Readiness](OUTLANDS-V4.3.9-INCIDENT-RESTORE-READINESS.md)

[V4.3.11 Restore Impact Preview](OUTLANDS-V4.3.11-RESTORE-IMPACT-PREVIEW.md) adds a comparison against the services configured on the device.
