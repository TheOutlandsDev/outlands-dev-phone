# Outlands V4.2 hiphi hardware pilot package

The Motorola Edge+ (2022) XT2201-3 candidate is a full Android 16 A/B OTA built from the hardware-tested Outlands V4.1.3 images. It carries forward the Goodix touchscreen modules, the Motorola fingerprint startup configuration and FPC module, and the Recovery snapshot fix.

V4.2 adds the Settings colors and search styling, a dark theme default, and an Outlands V4.2 build label. It includes the existing boot animation, red-wall wallpaper, and Outlands Home 0.40.0. The launcher APK is byte-identical to V4.1.3 because the release did not have a verified matching signer for the newer Home build.

Both packages passed ZIP integrity, whole-package and payload signature verification, and independent extraction of all 11 partitions. The packaged Recovery, boot, vendor, vendor boot, and vendor driver images match the hardware-tested V4.1.3 checksums. Android's overlay tool accepted eight framework mappings and fifteen Settings mappings with resource policy enforcement enabled.

The return OTA restores V4.1.3 userspace and updates its build dates to an hour after the V4.2 candidate. Both packages keep the same device target, security patch level and recovery trust anchor. The staged packages use the existing Android test credentials and are intended for an unlocked lab handset. Both packages passed PC verification. The V4.2 hardware pilot passed on one handset. The return installation remains untested.

## Hardware pilot

Outlands V4.2 passed a supervised no-wipe upgrade on one supported Motorola handset. Touch worked in Recovery and Android, and the enrolled fingerprint unlocked the phone after the first normal unlock. Existing Notebook and Casefiles entries opened after the upgrade. The Google add-on installed in Recovery before the first Android boot. A read-only monitoring dashboard also loaded over the configured private network.

Android marked the boot successful and completed the snapshot merge and cleanup. The encrypted backup files matched their authenticated receipts before and after the upgrade. The return OTA remains available for a separate rollback test. These results cover a single handset and the installed Home 0.40.0 build.

The Cuttlefish startup rendering delay remains a separate test case.
