# Schema

The schema is a compact public version of a synthetic enterprise operating model.

## Core Tables

| Table | Grain | Key | Notes |
| --- | --- | --- | --- |
| `teams` | team | `team_id` | Department, cost center, operating system |
| `employees` | employee | `employee_id` | Synthetic employee profile and team membership |
| `services` | service | `service_id` | Product surfaces and backend services |
| `accounts` | account | `account_id` | Synthetic B2B customer accounts |
| `projects` | project | `project_id` | Cross-functional initiatives |
| `support_tickets` | ticket | `ticket_id` | Customer and internal support cases |
| `slack_threads` | thread | `thread_id` | Collaboration threads linked to work |
| `jira_tasks` | task | `task_id` | Work items and incident follow-up tasks |
| `pull_requests` | PR | `pr_id` | Engineering changes linked to tasks |
| `deployments` | deployment | `deployment_id` | Service deployments linked to PRs |
| `incidents` | incident | `incident_id` | Customer-visible or internal incidents |
| `account_health_daily` | account x date | `health_id` | Daily account-health snapshots |

## Design Rules

- IDs are stable and synthetic.
- Records use consistent foreign keys.
- Sensitive fields are omitted rather than masked.
- Examples favor business-readable values over opaque payloads.
- Event stream entries reference table IDs for replay and audit tasks.
