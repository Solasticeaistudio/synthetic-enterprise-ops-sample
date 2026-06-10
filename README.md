# Synthetic Enterprise Operations Sample

A small public sample of the Solstice synthetic enterprise operating environment:
linked data across teams, projects, support, CRM, incidents, collaboration, and
engineering execution.

This is designed for RAG demos, enterprise-search prototypes, agent evaluation,
workflow automation testing, and analytics dashboard scaffolds.

## What This Shows

Most AI demos use isolated tables or generic tickets. This sample shows a
connected operating picture:

- a support escalation links to an account, Slack thread, Jira task, pull request,
  deployment, incident, and account-health signal
- projects and tasks connect to services, teams, and customers
- incidents create follow-up work and commercial risk
- agent tasks can require multi-hop retrieval instead of a single flat lookup

## Contents

| Path | Purpose |
| --- | --- |
| `data/*.csv` | Small relational synthetic sample tables |
| `data/enterprise_ops_events.jsonl` | Replay-style event stream for agent tasks |
| `schemas/table_schema.json` | Machine-readable table and join contract |
| `docs/DATASET_CARD.md` | Dataset-card style description |
| `docs/EXAMPLE_AGENT_TASKS.md` | Example agent/RAG evaluation tasks |
| `audit/audit_report.json` | Deterministic validation output |
| `scripts/generate_sample.py` | Rebuild the synthetic sample |
| `scripts/validate_sample.py` | Validate table joins and counts |

## Quick Start

Regenerate the sample:

```bash
python scripts/generate_sample.py
```

Validate the sample:

```bash
python scripts/validate_sample.py
```

## Dataset Scope

The sample includes:

- teams
- employees
- services
- accounts
- projects
- support tickets
- Slack-style threads
- Jira-style tasks
- pull requests
- deployments
- incidents
- account health snapshots
- metric definitions
- dashboard suggestions
- replay events

## Public-Safe Boundaries

This repository is intentionally small and sanitized. It does not include the
private SIMA generator engine, commercial customer packs, production prompts,
private orchestration logic, internal archives, or large generated datasets.

## Why It Matters

Enterprise agents need data that behaves like a company actually operating. The
useful test is not whether an agent can summarize one record. The useful test is
whether it can follow evidence across systems, respect permissions, explain
tradeoffs, and produce an auditable recommendation.

This sample is a compact public artifact for that idea.
