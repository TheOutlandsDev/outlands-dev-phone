# Outlands Home V4.4.2 · Personalization Backup

Home can now save your custom app names, icons, folders and workspace visibility in the same encrypted backup as your favorites, selected workspace, services and pins.

[See the restored folder in the gallery](OUTLANDS-SCREENSHOTS.md#personalization-backup-in-cuttlefish)

## Save your layout

1. Open **Outlands settings → Back up Home settings**.
2. Enter and confirm a private passphrase. Keep it separately from the file.
3. Tap **Save & Verify**, choose a destination and wait for **Ready**. Home reopens the saved file to check it.

Save another copy after changing the layout you want to keep. Each backup reflects the settings at the time you saved it.

## Review before restoring

Open **Restore Home settings → Choose backup file**, enter the passphrase and tap **Review restore**. Check how many styles and hidden workspace entries are included. Review missing apps, identity mismatches and any existing settings that would be replaced or removed.

Choose **Restore settings** to apply all supported Home settings together. Cancel to leave the current layout unchanged. Install apps separately through Android. App contents, permissions, Notebook and Casefiles are outside this backup.

## When an app is missing

Reinstall the original app and reopen **App Center**. Home keeps the saved rules while the app is missing. The app’s signing identity must match. A changed launcher component can also prevent its custom name or icon from returning.

In the offline demo, **Ops Radar** was the only app in **Outlands Kit** until Pocket returned. Reinstalling the matching Pocket app brought back **Ops Vault** with its Shield icon. Both apps appeared in Ops, while the saved Lab rule kept Ops Vault hidden there. No second restore was needed.

## What we tested

A Motorola upgrade and restore confirmed that the matching app recovered its name, icon, folder and workspace rule. In a clean offline Android guest, Home rejected a damaged backup and left settings unchanged during preview. An app signed by a different developer kept its own appearance. The matching layout survived a guest reboot.

[Customize names, icons and folders](OUTLANDS-V4.4.1-PERSONALIZATION.md)
