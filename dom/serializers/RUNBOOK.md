# Serializers integration runbook

Flows owned by this component. Counterparts are given as they appear in the corp CMDB.

## Outbound flows

| Flow | Counterpart | Transport | Schedule |
|---|---|---|---|
| Telemetry ping export | `integration-scheduler-apac` | HTTPS | on each release |
| Telemetry ping export | `General Ledger Reporting Mart AMER` | SFTP | 06:30 UTC on business days |

## On call

If a flow fails twice in a row, open an incident on the counterpart's queue and pause the scheduler with `corpctl pause serializers`.
