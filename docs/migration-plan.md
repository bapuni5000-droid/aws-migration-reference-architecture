# Migration plan

## Phase 1 — Assess
Inventory services, dependencies, traffic, data stores and operational requirements.

## Phase 2 — Containerize
Package the application and externalize configuration and secrets.

## Phase 3 — Network
Create isolated VPC subnets and security boundaries.

## Phase 4 — Data
Select a managed database strategy and define backup/restore procedures.

## Phase 5 — Observability
Add application logs, metrics, alarms and dashboards.

## Phase 6 — Cutover
Use a staged deployment, validate health metrics, then switch traffic.

Never commit credentials or run Terraform against production without reviewing the generated plan.
