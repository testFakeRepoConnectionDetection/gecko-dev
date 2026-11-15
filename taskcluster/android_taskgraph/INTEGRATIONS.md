# Android Taskgraph integration runbook

Flows owned by this component. Counterparts are given as they appear in the corp CMDB.

## Outbound flows

| Flow | Counterpart | Transport | Schedule |
|---|---|---|---|
| Telemetry ping export | `KYCREPBUI` | KAFKA | 06:30 UTC on business days |
| Telemetry ping export | `atm-network-switch` | SFTP | real time |
| Telemetry ping export | `esg-scores-feed` | KAFKA | hourly |

## On call

If a flow fails twice in a row, open an incident on the counterpart's queue and pause the scheduler with `corpctl pause android-taskgraph`.
