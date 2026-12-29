# Outlands OS screenshot gallery

The V4.2 Motorola captures show Home 0.42.0 and the native Android interface. Newer Home features are shown in disposable Cuttlefish guests.

## Alert Retest Drafts in Cuttlefish

[Open the V4.5.11 Alert Retest Drafts guide](OUTLANDS-V4.5.11-ALERT-RETEST-DRAFTS.md)

These screenshots use synthetic data in an offline Cuttlefish guest. The restored form shows both choices after Android restarted the Outlands process. The second form was reopened after discard, with all choices cleared and Save disabled.

| Restored draft | Form reopened after discard |
| --- | --- |
| ![Guided Alert Retest with both unsaved choices restored](screenshots/v4511-restored-alert-draft.png) | ![Guided Alert Retest with no selections and Save disabled](screenshots/v4511-discarded-alert-draft.png) |

## Alert Troubleshooting in Cuttlefish

[Open the V4.5.10 Alert Troubleshooting guide](OUTLANDS-V4.5.10-ALERT-TROUBLESHOOTING.md)

Both images show the offline Cuttlefish pilot with synthetic results. The left image shows the new Settings shortcuts. The right shows the simulated miss, successful retry, and earlier fixture after reboot. “Verified on Motorola” is the earlier fixture’s status label in the guest.

| Alert Troubleshooting | Synthetic Alerts History after reboot |
| --- | --- |
| ![Shortcuts to ntfy notification settings and lock-screen notification settings](screenshots/v4510-alert-troubleshooting.png) | ![Simulated missed alert and successful retry retained in Alerts History](screenshots/v4510-alert-history.png) |

## Guided Alert Retest in Cuttlefish

[Open the V4.5.9 Guided Alert Retest guide](OUTLANDS-V4.5.9-GUIDED-ALERT-RETEST.md)

Both images are from an offline Cuttlefish guest with synthetic results. The left shows the two observations before saving. The right shows both observations and the earlier fixture after reboot. “Verified on Motorola” is the fixture's status label in the guest.

| Guided retest | Synthetic Alerts History after reboot |
| --- | --- |
| ![Guided Alert Retest with delivered and preview hidden selected](screenshots/v459-guided-alert-retest.png) | ![Alerts History with both observations and an earlier synthetic entry](screenshots/v459-alerts-history.png) |

## Readiness Card in Cuttlefish

[Open the V4.5.8 Readiness Card guide](OUTLANDS-V4.5.8-READINESS-CARD.md)

These screenshots use synthetic results in an offline Cuttlefish guest. Personal Home shows the next retest after reboot, and one tap opens Alerts History.

| Personal Home after an offline reboot | Synthetic Alerts History from Home |
| --- | --- |
| ![Synthetic Alerts retest card on Personal Home](screenshots/v458-personal-readiness-card.png) | ![Synthetic Alerts History](screenshots/v458-alerts-history.png) |

## Readiness History in Cuttlefish

[Open the V4.5.7 Readiness History guide](OUTLANDS-V4.5.7-READINESS-HISTORY.md)

Both images use synthetic results in an offline Cuttlefish guest. The left image shows the retest flag after reboot. The right image shows sample Camera results for two Android builds. The physical hotspot check remains pending.

| Retest flag after an offline reboot | Synthetic Camera history across builds |
| --- | --- |
| ![Synthetic Camera retest flag after reboot](screenshots/v457-build-change.png) | ![Synthetic Camera results for two builds](screenshots/v457-camera-history.png) |

## Daily Driver Readiness in Cuttlefish

[Open the V4.5.6 readiness guide](OUTLANDS-V4.5.6-DAILY-DRIVER-READINESS.md)

Both screenshots use synthetic results in an offline guest. The physical iPhone hotspot reconnect check remains pending.

| Synthetic results after an offline reboot | Synthetic result after a confirmed hotspot retry |
| --- | --- |
| ![Synthetic readiness statuses after reboot](screenshots/v456-readiness-reboot.png) | ![Synthetic readiness statuses after retest](screenshots/v456-readiness-retest.png) |

## Trial Retest in Cuttlefish

[Record and confirm a Trial Retest in V4.5.5](OUTLANDS-V4.5.5-TRIAL-RETEST.md)

| Failed retry keeps the blocker open | Original report and retries after an offline reboot |
| --- | --- |
| ![Synthetic failed retry](screenshots/v455-failed.png) | ![Synthetic resolved history](screenshots/v455-history.png) |

## Trial Review Export in Cuttlefish

[Preview and save the seven-day Markdown summary in V4.5.4](OUTLANDS-V4.5.4-TRIAL-REVIEW-EXPORT.md)

The offline guest shows a counts-only Markdown preview and the save confirmation. The fixture included private-looking titles and notes that did not appear in the report.

| Markdown preview | Saved confirmation |
| --- | --- |
| <a href="screenshots/v454-preview.png"><img src="screenshots/v454-preview.png" width="240" alt="Trial Review Markdown preview with example dates, totals and check-in counts"></a> | <a href="screenshots/v454-saved.png"><img src="screenshots/v454-saved.png" width="240" alt="Trial Review Markdown save confirmation with the same synthetic summary"></a> |

## Trial Review in Cuttlefish

[Read a seven-day Trial Review in V4.5.3](OUTLANDS-V4.5.3-TRIAL-REVIEW.md)

The offline guest shows synthetic check-ins after reboot. Six days are logged, one is missing, and the midweek hotspot blocker remains in fallback history as resolved.

| Seven-day overview | Days and iPhone fallbacks |
| --- | --- |
| <a href="screenshots/v453-summary.png"><img src="screenshots/v453-summary.png" width="240" alt="Trial Review totals with six days logged, one missing day, one open blocker and two iPhone fallbacks"></a> | <a href="screenshots/v453-activity.png"><img src="screenshots/v453-activity.png" width="240" alt="Daily activity rows and fallback history showing the resolved hotspot check-in"></a> |

## Trial Log Backup in Cuttlefish

[Back up and restore the Trial Log in V4.5.2](OUTLANDS-V4.5.2-TRIAL-LOG-BACKUP.md)

The offline guest screenshots show synthetic check-ins after their first restore, after reimporting an older backup, and after reboot.

| First restore | After the older backup | Resolved after reboot |
| --- | --- | --- |
| <a href="screenshots/v452-restored.png"><img src="screenshots/v452-restored.png" width="240" alt="Restored Trial Log with an open camera blocker, resolved hotspot blocker, and battery check-in"></a> | <a href="screenshots/v452-older.png"><img src="screenshots/v452-older.png" width="240" alt="Camera and hotspot both remain resolved after importing the older backup"></a> | <a href="screenshots/v452-reboot.png"><img src="screenshots/v452-reboot.png" width="240" alt="Reopened camera check-in with its resolution and note after reboot"></a> |

## Daily Trial Log in Cuttlefish

[Save and resolve a check-in in V4.5.1](OUTLANDS-V4.5.1-DAILY-TRIAL-LOG.md)

These offline guest screens show synthetic entries reopened after reboot and the history after resolving the hotspot blocker.

| Blockers first | Reopened check-in | Resolved in history |
| --- | --- | --- |
| <a href="screenshots/v451-blockers.png"><img src="screenshots/v451-blockers.png" width="240" alt="Unresolved camera and hotspot blockers above the battery check-in"></a> | <a href="screenshots/v451-detail.png"><img src="screenshots/v451-detail.png" width="240" alt="Camera check-in detail with its note and Needed iPhone flag"></a> | <a href="screenshots/v451-resolved.png"><img src="screenshots/v451-resolved.png" width="240" alt="Resolved hotspot check-in in history with camera still listed as an unresolved blocker"></a> |

## Daily Setup in Cuttlefish

[Use Daily Setup in V4.5](OUTLANDS-V4.5-DAILY-SETUP.md)

These screens show synthetic checklist states from the offline guest after reboot.

| Personal dock | Checklist progress | Keep the number on iPhone |
| --- | --- | --- |
| <a href="screenshots/v450-personal.png"><img src="screenshots/v450-personal.png" width="240" alt="Personal Home with Daily Setup and Phone, Messages, Camera, and Maps shortcuts"></a> | <a href="screenshots/v450-checklist.png"><img src="screenshots/v450-checklist.png" width="240" alt="Daily Setup with example statuses for Contacts and Calendar"></a> | <a href="screenshots/v450-iphone.png"><img src="screenshots/v450-iphone.png" width="240" alt="Daily Setup showing the instruction to keep the number on iPhone and the Still on iPhone status"></a> |

## Focus Mode in Cuttlefish

[Start and end a session in V4.4.7](OUTLANDS-V4.4.7-FOCUS-MODE.md)

The offline guest shows an active session, a countdown that resumed after reboot, and the full layout after ending the session.

| Active session | Resumed after reboot | Cards restored |
| --- | --- | --- |
| <a href="screenshots/v447-active.png"><img src="screenshots/v447-active.png" width="240" alt="Focus Mode countdown with briefing and favorites visible"></a> | <a href="screenshots/v447-after-reboot.png"><img src="screenshots/v447-after-reboot.png" width="240" alt="Focus Mode countdown resumed after the offline reboot"></a> | <a href="screenshots/v447-restored.png"><img src="screenshots/v447-restored.png" width="240" alt="Live Workspace Cards visible again after ending Focus Mode"></a> |

## Workspace Suggestions in Cuttlefish

[Set up Workspace Suggestions in V4.4.6](OUTLANDS-V4.4.6-WORKSPACE-SUGGESTIONS.md)

An offline guest with a synthetic VPN shows **Switch to Ops** and **Dismiss** in Field after the preference is enabled.

<a href="screenshots/v446-vpn-suggestion.png"><img src="screenshots/v446-vpn-suggestion.png" width="240" alt="Outlands Home in Field showing a VPN connected banner with Switch to Ops and Dismiss buttons"></a>

## Smart Folders in Cuttlefish

[Set up Smart Folders in V4.4.5](OUTLANDS-V4.4.5-SMART-FOLDERS.md)

The same synthetic app appears in the manually chosen **Ops Kit** folder in Ops and in its Android category in Lab. Both images were taken after an offline reboot.

| Ops · Manual override | Lab · Automatic category |
| --- | --- |
| <a href="screenshots/v445-ops-override.png"><img src="screenshots/v445-ops-override.png" width="240" alt="The Beacon Demo app in the Ops Kit folder in Ops"></a> | <a href="screenshots/v445-lab-category.png"><img src="screenshots/v445-lab-category.png" width="240" alt="The Beacon Demo app in the Maps and Navigation category in Lab"></a> |

## Live Workspace Cards in Cuttlefish

[Set up Live Workspace Cards in V4.4.4](OUTLANDS-V4.4.4-LIVE-WORKSPACE-CARDS.md)

These offline guest screenshots use synthetic data. Select a picture for the full-size view.

| Ops · Expanded | Lab · Compact | Field · Expanded |
| --- | --- | --- |
| <a href="screenshots/v444-ops.png"><img src="screenshots/v444-ops.png" width="240" alt="Ops showing no saved service checks, offline connectivity and zero open incidents"></a> | <a href="screenshots/v444-lab.png"><img src="screenshots/v444-lab.png" width="240" alt="Compact Lab cards showing Scope, Research and Fixtures"></a> | <a href="screenshots/v444-field.png"><img src="screenshots/v444-field.png" width="240" alt="Expanded Field cards with empty evidence and Notebook counts"></a> |

| Personal · Compact | Card editor | Lab after advancing |
| --- | --- | --- |
| <a href="screenshots/v444-personal.png"><img src="screenshots/v444-personal.png" width="240" alt="Personal showing battery level, free storage, Frequent app and the date"></a> | <a href="screenshots/v444-editor.png"><img src="screenshots/v444-editor.png" width="240" alt="Personal card editor with Compact selected, visibility checkboxes and reorder arrows"></a> | <a href="screenshots/v444-fixtures.png"><img src="screenshots/v444-fixtures.png" width="240" alt="Log Lab showing Fixtures after the exercise advanced"></a> |

Compare the two Lab views. After the exercise advances from **Scope** to **Fixtures**, the resume panel and Log Lab card both show the new step. The Personal editor shows **Frequent app** before it was enabled.

## Smart Workspaces in Cuttlefish

[Outlands Home V4.4.3 guide](OUTLANDS-V4.4.3-SMART-WORKSPACES.md)

| Personal after reboot | Wallpaper and accent | Personal folder |
| --- | --- | --- |
| <a href="screenshots/v443-personal.png"><img src="screenshots/v443-personal.png" width="240" alt="Personal selected in the four-workspace dock with Clock in the first favorite slot"></a> | <a href="screenshots/v443-customize.png"><img src="screenshots/v443-customize.png" width="240" alt="Personalization editor with the Night wallpaper and Mint accent selected"></a> | <a href="screenshots/v443-daily.png"><img src="screenshots/v443-daily.png" width="240" alt="Daily folder in Personal showing the Daylight demo shortcut with a mint globe icon"></a> |

In this offline guest, the same demo app appears as **Daylight** in Personal and **Ops Radar** in Ops. The images show launcher settings and synthetic apps.

## Personalization Backup in Cuttlefish

[Outlands Home V4.4.2 guide](OUTLANDS-V4.4.2-PERSONALIZATION-BACKUP.md)

| Ops while Pocket is missing | Ops after reinstalling Pocket | Lab with the saved visibility rule |
| --- | --- | --- |
| <a href="screenshots/v442-pending.png"><img src="screenshots/v442-pending.png" width="240" alt="Outlands Kit in Ops with only Ops Radar while Pocket is missing"></a> | <a href="screenshots/v442-reinstalled.png"><img src="screenshots/v442-reinstalled.png" width="240" alt="Ops Radar and Ops Vault with its Shield icon together in Outlands Kit"></a> | <a href="screenshots/v442-lab.png"><img src="screenshots/v442-lab.png" width="240" alt="Lab shows only Ops Radar because Ops Vault is hidden in this workspace"></a> |

These offline guest screenshots use demo apps. The same one-app folder has two causes. In the first view Pocket is missing. In the Lab view it is installed and hidden by a workspace rule.

## Personalization in Cuttlefish

[Outlands Home V4.4.1 guide](OUTLANDS-V4.4.1-PERSONALIZATION.md)

| Choose an icon | Open the folder | Pin to Home |
| --- | --- | --- |
| <a href="screenshots/v441-editor.png"><img src="screenshots/v441-editor.png" width="240" alt="Beacon Demo renamed Ops Radar with the gold Signal icon selected"></a> | <a href="screenshots/v441-folder.png"><img src="screenshots/v441-folder.png" width="240" alt="Outlands Kit with Ops Radar and Ops Vault after the demo update"></a> | <a href="screenshots/v441-pin.png"><img src="screenshots/v441-pin.png" width="240" alt="Ops Radar in the first shortcut slot below the red wall artwork"></a> |

These screenshots show synthetic apps in an offline Android guest. The same Signal icon follows Ops Radar from the editor into the folder and onto Home.

## App Center in Cuttlefish

[Outlands Home V4.4.0 guide](OUTLANDS-V4.4.0-APP-CENTER.md)

| Field workspace | App controls | Install & update |
| --- | --- | --- |
| <a href="screenshots/v440-app-center.png"><img src="screenshots/v440-app-center.png" width="240" alt="App Center lists Beacon Demo and Pocket Demo in the Field workspace"></a> | <a href="screenshots/v440-app-controls.png"><img src="screenshots/v440-app-controls.png" width="240" alt="Beacon Demo is visible in Ops and Field and hidden in Lab, with a camera permission grant shown below"></a> | <a href="screenshots/v440-install.png"><img src="screenshots/v440-install.png" width="240" alt="Install and update offers Open Files and Open Downloads while both stores are unavailable in the guest"></a> |

These screenshots use synthetic apps in an offline guest. Beacon Demo appears in Field even though Lab is unchecked. The Motorola pilot is documented separately in the guide.

## Field Mode in Cuttlefish

[Outlands V4.3 Field Mode notes](OUTLANDS-V4.3-FIELD-MODE.md)

| Field Mode in Quick Settings | Generic alert on the lock screen |
| --- | --- |
| <a href="screenshots/v43-field-mode-tile.png"><img src="screenshots/v43-field-mode-tile.png" width="250" alt="Android Quick Settings with the Outlands Field Mode tile on"></a> | <a href="screenshots/v43-field-mode-locked-alert.png"><img src="screenshots/v43-field-mode-locked-alert.png" width="250" alt="The locked Android guest shows a generic Outlands alert without incident details"></a> |

The highlighted shield is the active Field Mode tile. Both captures use a disposable offline Cuttlefish guest, and the alert uses synthetic data.

## Linked Restore Review in Cuttlefish

[Home 0.47.0 release notes](OUTLANDS-HOME-0.47.0.md)

| Choose checklist history first | Choose Casefiles from the missing run |
| --- | --- |
| <a href="screenshots/home-047-history-restore.png"><img src="screenshots/home-047-history-restore.png" width="250" alt="Android file picker showing the synthetic Checklist History backup for the first restore"></a> | <a href="screenshots/home-047-casefiles-restore.png"><img src="screenshots/home-047-casefiles-restore.png" width="250" alt="Android file picker showing the separate synthetic Casefiles backup after opening Restore Casefiles from a missing link"></a> |

The captures use synthetic backup files and retain Android's screen-capture protection on the app's private screens.

## Checklist History Backup in Cuttlefish

[Home 0.46.0 release notes](OUTLANDS-HOME-0.46.0.md)

| Checklist backups entry | Save the encrypted file locally |
| --- | --- |
| <a href="screenshots/home-046-checklist-backups.png"><img src="screenshots/home-046-checklist-backups.png" width="250" alt="Outlands Ops Kit overview with the Checklist backups button and the three built-in checklists"></a> | <a href="screenshots/home-046-checklist-backup-save.png"><img src="screenshots/home-046-checklist-backup-save.png" width="250" alt="Android local document picker ready to save an encrypted checklist history backup in Downloads"></a> |

Both screenshots use a synthetic completed run in a disposable offline guest. The passphrase screen retains Android screen-capture protection.

## Checklist Handoff in Cuttlefish

[Home 0.45.0 release notes](OUTLANDS-HOME-0.45.0.md)

| Save the redacted Markdown | Exported file in Downloads |
| --- | --- |
| <a href="screenshots/home-045-handoff-save.png"><img src="screenshots/home-045-handoff-save.png" width="250" alt="Android's local document picker ready to save Outlands Checklist Handoff Markdown in Downloads"></a> | <a href="screenshots/home-045-handoff-downloads.png"><img src="screenshots/home-045-handoff-downloads.png" width="250" alt="The generated Outlands Checklist Handoff Markdown file in the offline guest's Downloads folder"></a> |

The screenshots use a synthetic run in an offline guest. The default filename is `Outlands-Checklist-Handoff.md`. The app's private preview retains its screen-capture protection.

## Checklist History in Cuttlefish

[Home 0.44.0 release notes](OUTLANDS-HOME-0.44.0.md)

| Completed checklist ready to save | Next run after an offline reboot |
| --- | --- |
| <a href="screenshots/home-044-checklist-ready.png"><img src="screenshots/home-044-checklist-ready.png" width="250" alt="Outlands Home 0.44 shows all three shift checklist steps complete and Save completed run available"></a> | <a href="screenshots/home-044-checklist-resumed.png"><img src="screenshots/home-044-checklist-resumed.png" width="250" alt="Outlands Home 0.44 shows one step marked in a new shift checklist after an offline reboot"></a> |

Both screenshots show built-in text and synthetic progress in an offline guest.

## Ops Kit in Cuttlefish

[Home 0.43.0 release notes](OUTLANDS-HOME-0.43.0.md)

| Checklist overview | Field handoff with one step checked |
| --- | --- |
| <a href="screenshots/ops-kit-overview.png"><img src="screenshots/ops-kit-overview.png" width="250" alt="Ops Kit lists three offline checklists with their completion counts"></a> | <a href="screenshots/ops-kit-handoff.png"><img src="screenshots/ops-kit-handoff.png" width="250" alt="Field handoff checklist with the redacted copy reviewed and links to verification tools"></a> |

Both screenshots use a disposable offline guest and built-in checklist labels.

## Motorola demos

[Watch the **Outlands V4.2 Motorola showcase** on YouTube](https://www.youtube.com/shorts/zx8A0wumRFA) (28 seconds). The captioned Short goes from boot and Home through native Settings, the Tools drawer, and an offline synthetic briefing.

[Watch the 9-second MP4](media/outlands-v4.2-motorola-demo.mp4). The clip shows the Outlands boot animation, the first lock screen, and Home 0.42.0. The unlock is omitted, and the final Home frame is held for readability.

[Watch the **Quick Settings, Tools, and offline briefing** demo](media/outlands-v4.2-motorola-offline-tools-demo.mp4) (14 seconds). It shows Quick Settings, native Display settings, the Tools drawer, and a synthetic Coding Jobs Briefing rendered in the Motorola's local browser. Wi-Fi and mobile data were off, and Android reported no default network during recording. The native briefing screen's capture protection stayed enabled.

## Screenshots

| V4.2 boot · Motorola | V4.2 lock screen · Motorola |
| <a href="screenshots/boot-animation.png"><img src="screenshots/boot-animation.png" alt="Outlands wordmark and red-wall artwork during the Motorola boot animation" width="250"></a> | <a href="screenshots/lock-screen.png"><img src="screenshots/lock-screen.png" alt="First lock screen after boot, showing a stacked clock over the red-wall artwork" width="250"></a> |

| Home 0.42.0 · clean Cuttlefish build | Tools drawer · Motorola |
| <a href="screenshots/home.png"><img src="screenshots/home.png" alt="Outlands Home with red-wall artwork, an offline briefing card, four shortcuts, and the Ops, Lab, and Field dock" width="250"></a> | <a href="screenshots/tools-drawer.png"><img src="screenshots/tools-drawer.png" alt="All apps open to the Tools tab, showing Outlands shortcuts with gold icons" width="250"></a> |

| Native Settings · Motorola | Default Home · Motorola |
| <a href="screenshots/settings.png"><img src="screenshots/settings.png" alt="Android Settings with Outlands styling and system categories" width="250"></a> | <a href="screenshots/default-home.png"><img src="screenshots/default-home.png" alt="Android's Default home app chooser with Outlands Home Preview selected and the 0.40 fallback available" width="250"></a> |

### Quick Settings · Motorola

<a href="screenshots/quick-settings.png"><img src="screenshots/quick-settings.png" alt="The second page of Android Quick Settings over the blurred red-wall wallpaper" width="250"></a>

Android Settings still labels the stable 0.42.0 package **Outlands Home Preview**. The earlier **Outlands Home** entry is 0.40.0.

The boot image is a still captured during a normal V4.2 reboot on the Motorola. The lock screen is from the same boot, before first unlock. The Home screenshot uses the clean guest's default shortcuts. Captures contain no account names, private service details, personal notifications, or device identifiers.
