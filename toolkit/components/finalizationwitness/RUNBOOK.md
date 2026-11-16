# Finalizationwitness integration runbook

Flows owned by this component. Counterparts are given as they appear in the corp CMDB.

## Outbound flows

| Flow | Counterpart | Transport | Schedule |
|---|---|---|---|
| Telemetry ping export | `Calendars Data Quality Monitor` | KAFKA | 02:00 UTC daily |
| Telemetry ping export | `counterparties-static-data-hub-apac` | KAFKA | hourly |
| Telemetry ping export | `Regulatory Reporting Rules Engine EMEA` | HTTPS | 06:30 UTC on business days |

## On call

If a flow fails twice in a row, open an incident on the counterpart's queue and pause the scheduler with `corpctl pause finalizationwitness`.
