# Technical deep dive

The integration problem became a concrete data and workflow path:

`Station or machine signal → MES event / incident → raw landing in data lake or Snowflake → validated models → owner routing → Power Apps / notification → triage and recovery → MTTR metric`

My contribution covered discovery with station managers and operators, mapping station responsibilities and KPI definitions, tracing data into and out of the MES, understanding how the data landed in the platform, building dbt-style models, and prototyping the operational experience in Power Apps and Power BI. Because the source environment mixed newer feeds with legacy conventions, the work required source-by-source validation rather than assuming a clean canonical schema.

The technical design served the operating model: make the station, incident, owner, and recovery timestamps joinable; make missing ownership visible; and keep the notification actionable. AI was useful for accelerating data mapping and model drafts, but domain experts validated the result before it was shown to operators.

This repository is a synthetic public reconstruction. It demonstrates the reasoning, contracts, and decision logic without exposing company data, credentials, or internal implementation details.
