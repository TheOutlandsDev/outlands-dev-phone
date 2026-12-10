# Migrating an Android launcher into a system image

Use a disposable [Cuttlefish guest](https://source.android.com/docs/devices/cuttlefish/get-started) to rehearse turning a user-installed launcher into a built-in app. This test covers package identity, saved data, and the user's Home choice. Qualify each hardware target and its recovery path separately.

## Prepare the two images

- Keep the package name and APK signer consistent with the installed app. Record the APK certificate fingerprint with `apksigner verify --print-certs`. Configure the system build to preserve the prebuilt APK signature, then check the embedded APK again. [Android build signing](https://source.android.com/docs/core/ota/sign_builds)
- Give the bundled APK a higher version code than the user-installed fixture. This lets the pilot distinguish running the baked APK from continuing to run the older copy in user data.
- Keep a stock Home option available in both images. Use the guest's own signing and update chain. Preserve a copy of the starting image for repeat runs.

## Prepare an APK for a presigned build import

A privileged prebuilt can require uncompressed DEX and native libraries. Run [the layout helper](../scripts/prepare-apk-layout.py) before alignment and signing. The helper preserves each archive entry’s content, stores DEX and native libraries, and rejects signed input. A synthetic archive test also checked that an existing output file stays intact.

```sh
python3 scripts/prepare-apk-layout.py example-unsigned.apk example-layout.apk
zipalign -P 16 -f 4 example-layout.apk example-aligned.apk
apksigner sign --ks example.jks --out example-signed.apk example-aligned.apk
apksigner verify --print-certs example-signed.apk
```

Use the existing app signing key for the replacement. After the build, compare the embedded APK byte-for-byte against the signed input and check the embedded certificate fingerprint.

## Run the upgrade with synthetic data

1. Boot the starting image. Install the signed launcher as a user app, select it in **Settings → Apps → Default apps → Home app**, and save a fictional briefing and shortcuts. Record the UID, package code path, version, briefing SHA-256, visible shortcuts, and selected Home.
2. Apply the guest image update using the same instance and user data. After reboot, check that the code path points to the baked APK, the UID is stable, and the briefing and shortcuts are still available.
3. Disconnect the guest, reboot, and open the briefing. Verify the checksum and the selected Home again. Switch to stock Home in Settings, then switch back. Reopen the briefing and check the saved Home choice after one more offline reboot.
4. Record each result and any limitation separately. Use synthetic data in shared test reports. Keep private keys, device inventories, and app backups in private storage. [Cuttlefish restart and data persistence](https://source.android.com/docs/devices/cuttlefish/restart)

## Synthetic pilot result

The Cuttlefish A/B update passed. The original launcher ran from user storage before the update. After the upgrade, Android loaded the higher-version copy from the product partition with the same app UID. The launcher kept both synthetic shortcuts, and the saved briefing and displayed summary hashes matched across offline reboots.

Stock Home and the new launcher were both selectable in Android Settings. Each selected Home persisted through its own offline reboot. During the pilot, the guest's native Home picker stalled once and recovered after closing and reopening Android's Permission Controller.

These results cover the virtual guest. Treat the physical phone's installation, boot, and recovery as separate acceptance checks.
