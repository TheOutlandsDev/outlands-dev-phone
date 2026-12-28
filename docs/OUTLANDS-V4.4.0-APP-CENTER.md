# Outlands Home V4.4.0 · App Center

Keep work apps in Ops, exercises in Lab and field tools in Field. **App Center** lets you choose which apps appear in each workspace and opens Android’s own screens for installs, updates and permissions.

[See the three App Center screenshots](OUTLANDS-SCREENSHOTS.md#app-center-in-cuttlefish)

## Choose where an app appears

1. Open **App Center → Manage** and select an app. You can also press and hold an icon and choose **App controls**.
2. Check the workspaces where you want the app to appear. For example, leave **Ops** and **Field** checked and clear **Lab**.
3. Return to Lab. The app disappears from the grid and search. To bring it back, open **Manage** and check **Lab** again.

Visibility is a layout preference. A hidden app can still run, and any existing Home pin stays visible. Workspace filters stay on this device and are excluded from portable Home settings backups.

## Inspect an app

The **App controls** screen shows the version, installer when available, signing certificate fingerprint and visible runtime permission grants. Use **App info & permissions** to change access in Android, or **Notifications** to open the app’s notification settings.

## Install or update a local app

Open **App Center → Install → Open Files**, select a trusted package and review Android’s confirmation. For a file copied from a computer, navigate to its folder in internal storage. In the offline guest, **Open Files → Download** worked when the Downloads shortcut declined a copied file.

## What passed

A Motorola and an offline Cuttlefish guest both installed and updated local demo apps. The updated app retained its first-run data and camera permission after reboot. App Center reflected the permission change when it was revoked. The Motorola also retained its Home settings, Notebook, Casefiles and checklist history.

The gallery uses synthetic apps in Cuttlefish. Google Play and F-Droid downloads and updates were outside these tests.
