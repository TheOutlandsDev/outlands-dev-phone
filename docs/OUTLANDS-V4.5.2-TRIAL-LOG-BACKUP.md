# Outlands Home V4.5.2 · Trial Log Backup & Restore

Open **Personal → Daily Setup → Daily Trial Log**. Tap **Back up**, enter a passphrase, and choose where to save the encrypted file. Home reads back the saved file to verify the write. Keep the passphrase separately from the backup.

To restore, tap **Restore**, select a Trial Log backup, and enter its passphrase. The preview shows how many check-ins will be added, how many blockers will be marked resolved, and how many existing entries will be kept. Confirm to apply changes.

Reimporting the same entries skips duplicates. A newer backup can resolve an open blocker. Once a blocker is resolved, importing an older copy keeps it resolved.

The offline guest restored a backup into an empty log and kept the resulting state through reboot. The Motorola pilot repeated the merge and duplicate checks after reboot using synthetic encrypted backups.

[See restored check-ins and the resolved entry](OUTLANDS-SCREENSHOTS.md#trial-log-backup-in-cuttlefish) · [Daily Trial Log guide](OUTLANDS-V4.5.1-DAILY-TRIAL-LOG.md)
