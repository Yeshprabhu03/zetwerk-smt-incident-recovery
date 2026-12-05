# Public reconstruction: data model

The model is intentionally small. It makes the accountability decision explicit without reproducing confidential schemas.

```mermaid
erDiagram
  STATION ||--o{ INCIDENT : raises
  STATION ||--o{ STATION_OWNERSHIP : has
  MANAGER ||--o{ STATION_OWNERSHIP : owns
  INCIDENT ||--o{ PRODUCTION_EVENT : correlates_to
  STATION ||--o{ PRODUCTION_EVENT : emits
  STATION { string station_id string line_id string station_type }
  MANAGER { string manager_id string team string channel }
  STATION_OWNERSHIP { string station_id string manager_id datetime effective_from datetime effective_to }
  INCIDENT { string incident_id string station_id datetime started_at datetime recovered_at string status }
  PRODUCTION_EVENT { string event_id string station_id datetime event_time string event_type }
```

Representative transformation layers:

| Layer | Model | Purpose |
|---|---|---|
| Staging | `stg_mes_events`, `stg_incidents` | Normalize source names, timestamps, and station IDs |
| Dimensions | `dim_stations`, `dim_managers` | Stable entities and operating context |
| Bridge | `bridge_station_ownership` | Effective-dated station-to-owner responsibility |
| Facts | `fct_incidents` | One incident record with lifecycle timestamps |
| Metric mart | `mart_mttr_by_station` | Recovery time by station, shift, and incident type |

Quality rules included in the public reconstruction: valid station IDs, one active owner per station, `recovered_at >= started_at`, duplicate source-event collapse, and exception routing when ownership is missing or ambiguous.
