# Shared integration runbook

Flows owned by this component. Counterparts are given as they appear in the corp CMDB.

## Outbound flows

| Flow | Counterpart | Transport | Schedule |
|---|---|---|---|
| Telemetry ping export | `liquidity-risk-exposure-calculator` | SFTP | hourly |
| Telemetry ping export | `counterparties-static-data-hub-emea` | KAFKA | every 15 min |
| Telemetry ping export | `tax-forms-vendor` | HTTPS | hourly |

## On call

If a flow fails twice in a row, open an incident on the counterpart's queue and pause the scheduler with `corpctl pause shared`.
