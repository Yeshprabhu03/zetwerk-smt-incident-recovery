# Electronics manufacturing orientation

This is a simplified, public-safe map of where the SMT incident workflow sits in an electronics manufacturing operation. It is an orientation model, not a claim about Zetwerk's confidential architecture.

```mermaid
flowchart LR
  IN[Incoming materials\ncomponents · reels · PCBs] --> SMT[SMT line\nprint · place · reflow · inspect]
  SMT --> AOI[AOI / inspection\ndefect detection]
  AOI --> ASSY[Assembly\nmanual and automated build]
  ASSY --> TEST[Functional test\nelectrical and system checks]
  TEST --> PACK[Pack and ship]
  SMT -. events .-> MES[MES\norders · output · downtime]
  AOI -. quality .-> QMS[QMS\ninspection · defects · NCRs]
  IN -. inventory .-> WMS[WMS\nstock · movement · locations]
  MES --> DATA[Data platform\ndata lake / Snowflake / dbt]
  QMS --> DATA
  WMS --> DATA
  DATA --> OPS[Operational tools\nPower Apps · Power BI · alerts]
```

The case study focuses on the loop from an SMT station event to the right accountable manager, then back to recovery and MTTR measurement.
