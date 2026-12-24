# Outlands Home 0.42.0

Home 0.42.0 is the stable release of the launcher tested in [the Preview and RC1 pilots](OUTLANDS-HOME-0.42-PREVIEW.md). It upgrades Preview in place. Home 0.40 remains available as a separate launcher.

## What passed

- In a clean offline Cuttlefish guest, RC1 restored encrypted Home settings, Notebook, and Casefiles exports. A fresh settings export matched the original favorites, selected workspace, and service catalog.
- On one Android lab handset, the app-only update from RC1 to 0.42.0 retained the settings across a reboot. The restore screens confirmed that the Notebook notes, Casefiles, and saved evidence were present.
- Android Settings switched the default to Home 0.40 and back. Pressing Home opened the selected launcher each time. The handset finished with 0.42.0 selected.

## Built-in launcher pilot

A supervised Outlands V4.2 upgrade with Home 0.42.0 built in passed on one Motorola Edge+ (2022), device codename `hiphi`. Recovery verified and installed the Google add-on before Android's first boot. Android booted from the updated slot and completed its snapshot merge and cleanup.

After first unlock, Home 0.42.0 opened as the default. Android Settings switched to Home 0.40.0 and back, and both launchers opened when selected. The authenticated contents of the post-update encrypted backups matched the pre-update backups for favorites, the selected workspace, Notebook, and Casefiles.

The pilot used a no-wipe update. The signed return OTA passed PC verification and was staged. Installing it and restoring the newer Home data after a return are separate hardware checks. These results cover one handset.

## Choose a launcher

Open **Settings → Apps → Default apps → Home app**. Choose **Outlands Home Preview** for 0.42.0 or **Outlands Home** for 0.40. The two apps have separate local data. Use their encrypted backup and restore screens when moving records between them.

[Screenshot gallery](OUTLANDS-SCREENSHOTS.md)
