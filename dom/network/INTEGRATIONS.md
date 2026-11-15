# Network integration runbook

Flows owned by this component. Counterparts are given as they appear in the corp CMDB.

## Outbound flows

| Flow | Counterpart | Transport | Schedule |
|---|---|---|---|
| Telemetry ping export | `FX Trade Blotter APAC` | HTTPS | 06:30 UTC on business days |
| Telemetry ping export | `Retail Accounts Customer Onboarding EMEA` | HTTPS | 02:00 UTC daily |
| Telemetry ping export | `artifact-mirror` | SFTP | hourly |

## On call

If a flow fails twice in a row, open an incident on the counterpart's queue and pause the scheduler with `corpctl pause network`.
