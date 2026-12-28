# Outlands Home V4.4.4 · Live Workspace Cards

Use **Live cards** below App Center to see the information you need in each workspace. Put the last service result first in Ops, for example, and keep your place in a Log Lab exercise when you switch away.

[View all four workspaces and the editor](OUTLANDS-SCREENSHOTS.md#live-workspace-cards-in-cuttlefish)

## Set up your cards

1. Choose **Ops**, **Lab**, **Field** or **Personal** in the dock. Scroll to **Live cards** and tap **Edit**.
2. Check the cards you want. Use the arrows to put them in order. **Compact** puts two cards side by side. **Expanded** adds detail in a single column.
3. Tap **Save cards**. The change applies to this workspace. Tap **Cancel** to discard a draft.

| Workspace | Available cards | Try it |
|---|---|---|
| Ops | Connection, Services, Incidents, Readiness | Put Services first. Open it to run a service check. |
| Lab | Log Lab, Fixtures, Research, Lab evidence | Open Log Lab, advance from Scope to Fixtures and return Home to see the next step. |
| Field | Casefile, Evidence, Last success, Notebook | See the evidence count and reopen the last selected case. |
| Personal | Battery, Storage, Calendar, Frequent app | Check the battery level, free storage and today's date. |

## What Refresh means

**Refresh** reads local data. The UTC time beside Live cards tells you when Home read it. A saved service result keeps its own timestamp. If a service passed yesterday and the device is offline today, refreshing the cards can still show yesterday’s pass. Open **Service Check** to run a new check.

**Frequent app** starts off. If you enable it, Home counts app launches from Personal in memory for the current session. Hiding the card clears those counts.

## Save a layout

Open **App Center → Tools → Outlands settings → Back up Home settings** and choose **Save & Verify**. The encrypted settings backup includes card order, visibility and layout style for all four workspaces. Readings and launch counts stay out of the backup. Keep a previous export if you may return to an older Home version.

## What was tested

The Motorola kept its four layouts and favorites through a reboot. Manual refresh worked in each workspace. The offline Cuttlefish guest restored a changed layout, matched the original layout checksum after reboot and rejected a damaged backup. The Motorola pilot skipped independent backup verification and did not apply a restore.

[Previous release · Smart Workspaces](OUTLANDS-V4.4.3-SMART-WORKSPACES.md)
