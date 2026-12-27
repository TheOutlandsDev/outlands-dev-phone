# Outlands V4.3.15 · Verified Rollback

Check whether an encrypted Home settings backup still matches your setup before you make a change. The check runs offline and leaves your settings in place.

## Check a backup

1. Open **Outlands settings → Verify rollback backup**. You can also start from **Restore Home settings**.
2. Select an encrypted Home settings file on the device.
3. Enter its passphrase and tap **Verify backup**.

| Result | What it means | What to do |
| --- | --- | --- |
| **Ready** | The file opened successfully. Favorites and their order, workspace, service catalog, All apps pins and Field Mode pins all match. | Keep the file if you want to return to this setup. |
| **Outdated** | The file opened, but some settings differ. | Review the categories and counts. Save a new backup if you want to keep the current setup. |
| **Unverified** | The check is incomplete, the file or passphrase could not be verified, or the backup lacks pin data. | Check the file and passphrase. For an older backup without pin data, create and verify a new one. |

For example, changing one pinned service address produces **Outdated** with **1 service address**. The screen keeps the address private. The result clears when you leave the screen, so run the check again after making changes.

## Offline testing

A Motorola running the updated Home showed **Ready** for a fresh backup made before the app update. The temporary test file was removed afterward. Saved Home settings, Notebook and Casefiles stayed unchanged. No restore was applied.

A separate offline test with synthetic data covered a changed address, an incorrect passphrase and an older backup without pin data. After the address was changed back and Home restarted, the result returned to **Ready**.

This check covers Home settings only. Keep separate backups of Notebook and Casefiles. Service connectivity and operating system recovery require separate tests.

[How Restore Safeguards handles service pins](OUTLANDS-V4.3.14-RESTORE-SAFEGUARDS.md)
