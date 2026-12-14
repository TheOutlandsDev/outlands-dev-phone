# Qualifying a touchscreen fix and recovery OTA

A touchscreen driver change can affect both Android and Recovery. Qualify both on the target hardware before promoting an update.

## Verify what the build shipped

- Pin the kernel, external modules and device tree for the target. Keep the previous working image and its matching update package available.
- Rebuild the affected touchscreen module against the candidate kernel. Read it back from the packaged images for Android and Recovery. If both environments use the same module, compare its hashes and check the module load configuration in each environment.
- Verify the candidate OTA and separate return OTA against the target device, signing chain and payload metadata. Check the return package's timestamp against the candidate, including any applicable partition timestamps. Review the package metadata for wipe and downgrade flags. [Android A/B system updates](https://source.android.com/docs/core/ota/ab)

## Rehearse the update on hardware

1. Confirm a restorable backup and a stable USB data connection. Make sure the PC lists the expected handset in ADB sideload mode when Recovery is waiting.
2. Check the installation result in Recovery before sending another package. The PC transfer percentage alone does not establish whether the update was applied.
3. If the device already uses a Google apps add-on, follow its LineageOS instructions for restarting into Recovery and applying the compatible package before Android's first boot. [LineageOS add-on guidance](https://github.com/LineageOS/lineage_wiki/blob/main/_includes/templates/device_upgrade.md)
4. Use physical touch to navigate Recovery, then boot Android and try a swipe, unlock and open Home. Verify the running build and access to saved data. Repeat those checks after applying the return OTA.

Record build verification, installation results and physical touch results separately. A matching module hash identifies the binary that shipped. Physical input tests establish whether it works on the device.
