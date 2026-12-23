# Outlands V4.2 Alpha 7.49 · Offline integration

Two clean Android 16 Cuttlefish guests completed four power cycles each. All eight cold starts restored Outlands Home as the default. All 48 measured navigation actions reached the expected screen. Both guests read back all 68 synthetic records after the final start.

| Measurement | Samples | Median | Slowest |
|---|---:|---:|---:|
| Screen enabled | 8 | 14.947 s | 15.332 s |
| Home resume callback | 8 | 16.302 s | 17.564 s |
| AppSearch initialization | 8 | 52.077 s | 61.946 s |
| Open Settings | 16 | 0.582 s | 1.048 s |
| Open Display | 16 | 0.292 s | 0.440 s |
| Return to Home | 16 | 0.127 s | 0.304 s |
| Storage VM exit | 8 | 2.469 s | 3.054 s |

## What the numbers mean

Screen enablement and the first Home resume callback use time since Android boot. A resume callback does not tell us when the first frame was visible. AppSearch reports the duration of its own initialization. These measurements overlap. The UI trial runs after storage initialization, so it does not establish responsiveness during that wait.

Each boot includes two trips from Home through native Settings and Display back to Home. Timing includes the test command, the Android activity transition and the window focus check. The first trip also checks the accessibility tree. Mixing first and repeat visits affects the median.

## Storage and shutdown

The probe started with 64 synthetic records per guest. Each round added one before powering off through Android's power menu. The probe compared the digest and 14 search results before and after navigation on each cold boot. All 224 search checks passed. The isolated storage service acknowledged encrypted startup and reported no index recovery on the measured boots.

Adaptive Shutdown alternated the lead guest and delayed the waiting guest's workload until its turn. Both primary readers confirmed all eight VM exits within five seconds, with no forced exit or missed callback. Setup boots and cleanup shutdowns are excluded.

## Scope

The guests used isolated networks, enforcing SELinux, a simulated controller and an emulator storage VM in non-protected mode. Outlands Home 0.42.0-alpha7.22 was installed as a test APK on fresh data. Settings and Display used the Android 16 image's native activities. The test covers functional persistence and navigation. It does not certify hardware-backed encryption, first-frame rendering, a fully themed ROM, handset performance or sudden power loss.

The next experiment should repeat the same navigation immediately after the launcher resumes, while the search service is still initializing.
