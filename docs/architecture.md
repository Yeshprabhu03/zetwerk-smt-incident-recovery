# Architecture

The original project sat inside a broader plant-integration program. The public reconstruction narrows the story to one operational loop:

```mermaid
flowchart LR
  A[Station or MES event] --> B[Incident record]
  B --> C[Station-to-owner mapping]
  C --> D[Alert workflow]
  D --> E[Responsible manager triage]
  E --> F[Recovery status]
  F --> G[MTTR dashboard]
```

Representative enterprise context:

```mermaid
flowchart TB
  ERP[ERP / SAP\nprocurement · inventory · finance]
  MES[MES\nproduction · utilization · output]
  QMS[QMS\ninspection · defects · non-conformance]
  PLM[PLM\ndesigns · specifications · BOM]
  WMS[WMS\nstock · movement · locations]
  ITSM[ITSM / ServiceNow\nincidents · maintenance · downtime]
  DATA[Data lake / Snowflake\ndbt models and governed data products]
  OPS[Power Apps · Power BI · notifications]
  ERP --> DATA; MES --> DATA; QMS --> DATA; PLM --> DATA; WMS --> DATA; ITSM --> DATA; DATA --> OPS
```

The second diagram is context, not a claim that every named system was part of the public reconstruction. The prototype implements the incident loop with synthetic local data.
