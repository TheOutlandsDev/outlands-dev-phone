# Outlands Home 0.42 Preview

Home 0.42 Preview was tested as a separate Android app alongside Home 0.40 on one lab handset. Android’s Home app selector lists both launchers, so the previous Home is available as a fallback.

## Migration tested

1. Export encrypted Home settings, Notebook, and Casefiles from the previous app.
2. Open Preview and restore each backup through its corresponding import screen.
3. Choose Preview under **Settings → Apps → Default apps → Home app**, restart Android, and unlock normally.
4. Verify the saved favorites and workspace, then review the Notebook and Casefiles imports to confirm the saved records are present.

After restart, the exported settings matched the original settings. The restore screens confirmed that the Notebook entries, Casefiles, and saved evidence were present. The Home selection made in Android Settings also persisted after restart.

Both apps have their own local data. Export and restore when moving new records between them.

## Release candidate 1

Home 0.42 RC1 was installed over USB as an update to Preview using the same app signing identity. The pilot used one lab handset and synthetic records.

After Android restarted, the synthetic Notebook note and Casefile reopened with their saved content, including the source note copied into the Casefile as evidence. Android Settings switched the default to Home 0.40 and back. Both launchers opened when Home was pressed, and the device finished with RC1 selected.
