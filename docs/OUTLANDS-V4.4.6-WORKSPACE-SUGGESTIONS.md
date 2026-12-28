# Outlands Home V4.4.6 · Workspace Suggestions

Home can offer **Switch to Ops** when Android reports an active VPN for Home while you are in Lab, Field or Personal. The suggestion is off by default.

## Enable the suggestion

1. Open **App Center → Tools → Outlands settings**.
2. Turn on **Suggest Ops when VPN connects**.
3. With a VPN active, return to a workspace other than Ops. Tap **Switch to Ops** to switch workspaces or **Dismiss** to stay where you are.

Either action handles the prompt for that connection. A new connection can bring it back. Turn the same setting off to hide the prompt. To check whether a specific service is reachable, open **Service Check**.

## Verification

An offline Cuttlefish guest tested the default, opt-in, both actions and reconnect. The Motorola pilot repeated those checks with Tailscale and verified that the enabled preference, favorites, card layouts and an existing Smart Folder override survived reboot.

[See the prompt in the offline guest](OUTLANDS-SCREENSHOTS.md#workspace-suggestions-in-cuttlefish) · [Previous release](OUTLANDS-V4.4.5-SMART-FOLDERS.md)
