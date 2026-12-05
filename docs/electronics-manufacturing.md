# Electronics manufacturing orientation

This is a simplified, public-safe map of where the SMT incident workflow sits in an electronics manufacturing operation. It is an orientation model, not a claim about Northstar Manufacturing's confidential architecture. The visual deliberately follows a left-to-right teaching sequence: shop floor, source systems, integration and data, then the people and workflows that use the result.

```mermaid
flowchart LR
  IN[Incoming materials\nreceiving · kitting · MSD] --> SMT[SMT line\nboard load · paste print]
  SMT --> PLACE[Pick & place\ncomponent mounting]
  PLACE --> REFLOW[Reflow oven]
  REFLOW --> AOI[AOI / SPI\ninspection]
  AOI --> TEST[ICT + functional test]
  TEST --> PACK[Depaneling · pack · ship]
  SMT -. events .-> MES[MES\norders · output · downtime]
  AOI -. quality .-> QMS[QMS\ninspection · defects · NCRs]
  IN -. inventory .-> WMS[WMS\nstock · movement · locations]
  MES --> DATA[Data platform\ndata lake / Snowflake / dbt]
  QMS --> DATA
  WMS --> DATA
  DATA --> INT[Integration + data management\nAPIs · orchestration · quality · governance]
  INT --> OPS[Operational tools\nPower Apps · Power BI · alerts]
  OPS --> USERS[Operations · quality · supply chain\nplant leadership]
```

Representative enterprise systems around the line include ERP/SAP, MES, QMS, PLM, WMS, and ITSM. The case study focuses on the loop from an SMT station event to the right accountable manager, then back to recovery and MTTR measurement.
