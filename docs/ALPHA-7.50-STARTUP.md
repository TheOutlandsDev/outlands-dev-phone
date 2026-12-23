# Outlands V4.2 Alpha 7.50 · Startup under load

**Hold the release.** On 16 offline cold starts, Settings stopped responding five times. On eight other starts, the first trip to Display took at least 15 seconds. Only three starts completed the navigation checks within the time limit. The lab keeps the stock Microdroid loader and the original CPU layout.

| Measurement | Stock | Direct ELF |
|---|---:|---:|
| Cold starts | 8 | 8 |
| Median AppSearch initialization | 55.22 s | 54.36 s |
| Median time from VM configuration to agent registration | 36.99 s | 35.22 s |
| Settings unresponsive | 1 | 4 |
| Other starts with a slow Display transition | 5 | 3 |
| Clean storage VM exits | 8 | 8 |
| Verified encrypted storage readbacks | 8 | 8 |

## Where the delay appeared

On every cold start, the test requested native Settings and then Display before the isolated storage VM acknowledged encrypted startup. The trial checked the expected focused activity. After AppSearch initialized, completed runs repeated the same navigation. Among the 11 runs with both measurements, the first Display transition took a median **18.058 seconds** during startup and **0.155 seconds** afterward. These measurements include command and focus-check overhead. The five interrupted runs count as failures and are excluded from the paired timing medians.

All five timeout traces showed the Settings main thread waiting in Android's hardware renderer. The render threads were in the emulator's Vulkan software rendering stack. These observations establish overlap with storage initialization. They do not establish that AppSearch caused the stalls.

## Optimization decision

Loading the nested kernel directly reduced median AppSearch initialization by 0.86 seconds. The guests ran sequentially, with stock first, so host load and run order can affect this difference. One direct-load run also exceeded the 1.5-second tolerance between guest and host timing for the unlock interval. The table uses Android's own AppSearch duration. Neither guest passed the strict release checks.

Both guests used eight virtual CPUs. Alternating between eight logical CPUs on four host cores and one logical CPU on each of eight cores produced mixed results. Spreading the workload increased the stock median from 54.29 to 55.69 seconds and decreased the direct-load median from 54.99 to 53.83 seconds.

## Data and scope

Each guest started with 64 synthetic records and added one per cycle. After every restart the probe verified the complete digest, 13 multilingual searches and a negative control. Both guests retained 72 records through final readback. Storage VM exits took at most 2.247 seconds across the measured cycles. The five interrupted runs required a separate data check after the dialog appeared.

This experiment used two clean Android 16 Cuttlefish guests with a test installation of Outlands Home, native Settings, enforcing SELinux and an isolated storage VM in non-protected emulator mode. It does not establish physical handset performance or hardware-backed encryption.

The next test should vary the graphics renderer while holding the kernel, screen resolution, storage policy and CPU layout fixed. Compare first-frame timings and Settings timeouts before considering another AppSearch change.
