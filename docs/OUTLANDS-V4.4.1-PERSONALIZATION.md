# Outlands Home V4.4.1 · Personalization

Give an app a shorter name, choose a gold Outlands icon and group related apps in App Center. A pinned app uses the same name and icon on Home. Android keeps the original app identity.

[See the editor, folder and Home pin](OUTLANDS-SCREENSHOTS.md#personalization-in-cuttlefish)

## Make a folder

1. Open **App Center → Manage**, select an app and tap **Personalize**. You can also press and hold its tile and choose **Personalize**.
2. Enter a display name, choose an icon and type a folder name. Tap **Save changes**. In the demo, Beacon becomes **Ops Radar** with the Signal icon in **Outlands Kit**.
3. Personalize a second app. Next to the folder field, tap **Choose**, select **Outlands Kit** and save. The demo uses **Ops Vault** with the Shield icon.
4. Open **App Center → Apps → Outlands Kit**. Tap a tile to launch it, or hold it and select **Pin to Home**.

Clear the folder field and save to move an app out of the folder. **Reset** previews the original appearance. Tap **Save changes** to keep it or **Cancel** to discard the draft.

## Find the original app

Search for either name. **Manage** shows the Android name, including for apps hidden in the current workspace. [Workspace visibility](OUTLANDS-V4.4.0-APP-CENTER.md#choose-where-an-app-appears) also controls which apps appear inside each folder.

## What survived testing

On a Motorola and in an offline Cuttlefish guest, both tiles opened the correct demo apps before reboot, after reboot and after updating one app. The folder title, names and icons stayed visually identical. The updated app retained its first-run data.

Personalization stays on this device and is currently outside portable Home settings backups. An update that changes an app’s launcher entry may require you to personalize it again.
