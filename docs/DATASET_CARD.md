# Dataset Card: Synthetic Enterprise Operations Sample

## Summary

This repository contains a small synthetic enterprise operations dataset. It
simulates a B2B software company running customer support, engineering delivery,
incident response, revenue operations, and internal coordination workflows.

The dataset is relational-first. Records are intentionally linked through stable
synthetic IDs so agents and analytics tools can perform multi-hop reasoning.

## Intended Uses

- RAG and enterprise-search demos
- agentic workflow evaluation
- internal copilot prototypes
- dashboard and BI templates
- knowledge graph experiments
- workflow automation testing
- audit-trail and evidence-chain demos

## Not Intended For

- training a production model as-is
- benchmarking real company performance
- making clinical, financial, legal, or security decisions
- representing any actual company, customer, employee, source code, or system

## Synthetic Data Statement

All records are generated from deterministic templates and synthetic vocabularies.
Names, accounts, systems, incidents, tasks, and events are fictional. The dataset
does not contain real personal data, production logs, secret material, customer
data, or private operational data.

## Tables

- `teams`
- `employees`
- `services`
- `accounts`
- `projects`
- `support_tickets`
- `slack_threads`
- `jira_tasks`
- `pull_requests`
- `deployments`
- `incidents`
- `account_health_daily`
- `metric_definitions`
- `dashboard_suggestions`

## Join Model

Common links:

- `team_id`
- `employee_id`
- `account_id`
- `service_id`
- `project_id`
- `ticket_id`
- `thread_id`
- `task_id`
- `pr_id`
- `deployment_id`
- `incident_id`

## Limitations

This is a compact public sample, not the full commercial SIMA enterprise
operations pack. It is optimized for readability and demo value. Cardinality,
distribution, and edge-case coverage are intentionally limited.

## License

CC BY 4.0 for dataset samples and documentation.
