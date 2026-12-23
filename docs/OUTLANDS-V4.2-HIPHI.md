# Outlands V4.2 hiphi hardware pilot package

The Motorola Edge+ (2022) XT2201-3 candidate is a full Android 16 A/B OTA built from the hardware-tested Outlands V4.1.3 images. It carries forward the Goodix touchscreen modules, the Motorola fingerprint startup configuration and FPC module, and the Recovery snapshot fix.

V4.2 adds the Settings colors and search styling, a dark theme default, and an Outlands V4.2 build label. It includes the existing boot animation, red-wall wallpaper, and Outlands Home 0.40.0. The launcher APK is byte-identical to V4.1.3 because the release did not have a verified matching signer for the newer Home build.

Both packages passed ZIP integrity, whole-package and payload signature verification, and independent extraction of all 11 partitions. The packaged Recovery, boot, vendor, vendor boot, and vendor driver images match the hardware-tested V4.1.3 checksums. Android's overlay tool accepted eight framework mappings and fifteen Settings mappings with resource policy enforcement enabled.

The return OTA restores V4.1.3 userspace and updates its build dates to an hour after the V4.2 candidate. Both packages keep the same device target, security patch level and recovery trust anchor. The staged packages use the existing Android test credentials and are intended for an unlocked lab handset. The packages have been verified on the PC. The V4.2 hardware pilot and the return installation are pending.

Before the pilot, verify a fresh encrypted backup and a working USB Recovery session. Check physical touch in Recovery and Android, enrolled fingerprint unlock, existing Home and Casefiles data, snapshot completion, and Grafana over Tailscale. The settings rendering delays observed in Cuttlefish remain a separate test case.
