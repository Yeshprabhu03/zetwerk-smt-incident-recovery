# Incident routing logic

The workflow is deterministic because accountability should never be guessed.

1. Receive a station event or incident record.
2. Normalize the station identifier and timestamp.
3. Find the effective-dated active owner for that station.
4. If exactly one owner exists, create an alert with the incident context and expected action.
5. If no owner or multiple owners exist, route to an operations exception queue instead of guessing.
6. Record acknowledgement, triage, and recovery timestamps.
7. Publish MTTR to the operational view.

```json
{
  "incident_id": "INC-1042",
  "station_id": "SMT-07",
  "owner": "manager-03",
  "team": "SMT operations",
  "action": "Acknowledge and begin triage"
}
```

AI-assisted analysis helped accelerate discovery, data mapping, and model creation. The production decision itself remains an explicit mapping with permissions and an exception path. Important failure cases include off-shift ownership, reassignment, duplicate events, a unavailable alert provider, reopened incidents, and station-ID drift.
