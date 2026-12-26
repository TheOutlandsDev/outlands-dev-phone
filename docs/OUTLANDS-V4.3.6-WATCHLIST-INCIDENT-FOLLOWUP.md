# Outlands V4.3.6 · Watchlist Incident Follow-up

Open **Field Mode → History → Create incident note**. Choose a failed check and **File as open**, then select a Casefile and save the reviewed note.

After a successful recheck, select the original failure in the service's recent History and choose **Attach recovery**. The same entry now shows the failure and recovery in UTC. The note includes the check outcomes and excludes service names, addresses and raw response text.

## Pilot results

- A Motorola Edge+ (2022) reopened the open note after an offline reboot. A successful recheck over Tailscale updated the same Casefile entry. The reopened note matched the preview and the case still showed one item.
- A Cuttlefish pilot used synthetic records to verify offline persistence, exclude an earlier success and an unrelated Casefile, and check that filing the same failure again created no duplicate.

[Previous Watchlist Incident Note release](OUTLANDS-V4.3.5-WATCHLIST-INCIDENT-NOTE.md)

V4.3.7 lets you resume open incidents whose original failed check has aged out of recent history. [Open Watchlist Incidents](OUTLANDS-V4.3.7-OPEN-WATCHLIST-INCIDENTS.md)
