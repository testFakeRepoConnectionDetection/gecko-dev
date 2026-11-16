# Processor integration runbook

Flows owned by this component. Counterparts are given as they appear in the corp CMDB.

## Outbound flows

| Flow | Counterpart | Transport | Schedule |
|---|---|---|---|
| Telemetry ping export | `credit-risk-risk-aggregator` | SFTP | 02:00 UTC daily |
| Telemetry ping export | `credit-risk-exposure-calculator-emea` | SFTP | hourly |
| Telemetry ping export | `corporate-actions-nav-calculator-apac` | HTTPS | 06:30 UTC on business days |

## On call

If a flow fails twice in a row, open an incident on the counterpart's queue and pause the scheduler with `corpctl pause processor`.
