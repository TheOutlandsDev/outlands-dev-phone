# Outlands Home 0.45.0 · Checklist Handoff

Open a saved run from **Ops Kit → Checklist history**, then select **Preview handoff**. The preview shows the selected checklist name, UTC completion time, and completed step count. **Choose destination** saves that preview as a Markdown document through Android's local file picker.

The export excludes Casefile titles, notes, and other runs. A completed linked run can still open its Casefile from the private history screen.

## What passed

- In an offline Cuttlefish guest, two runs were saved and one was exported. The Markdown matched the preview byte for byte, and both records remained in Checklist History.
- On one Motorola Edge+ (2022), a same-signer app update preserved the default Home after reboot. An existing run exported successfully, and its file matched the preview. Favorites, the selected workspace, Notebook entries, and Casefiles matched the pre-update checks.

The [public screenshots](OUTLANDS-SCREENSHOTS.md#checklist-handoff-in-cuttlefish) show Android's local save picker and the finished file in Downloads. They use a synthetic run in an offline guest.
