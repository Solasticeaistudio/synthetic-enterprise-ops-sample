from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / f"{name}.csv").open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def values(rows: list[dict[str, str]], field: str) -> set[str]:
    return {row[field] for row in rows if row.get(field)}


def main() -> None:
    accounts = read_csv("accounts")
    services = read_csv("services")
    tickets = read_csv("support_tickets")
    threads = read_csv("slack_threads")
    tasks = read_csv("jira_tasks")
    prs = read_csv("pull_requests")
    deployments = read_csv("deployments")
    incidents = read_csv("incidents")
    health = read_csv("account_health_daily")

    checks = {
        "tickets_join_accounts": values(tickets, "account_id") <= values(accounts, "account_id"),
        "tickets_join_services": values(tickets, "service_id") <= values(services, "service_id"),
        "tickets_join_threads": values(tickets, "linked_thread_id") <= values(threads, "thread_id"),
        "tickets_join_tasks": values(tickets, "linked_task_id") <= values(tasks, "task_id"),
        "prs_join_tasks": values(prs, "task_id") <= values(tasks, "task_id"),
        "deployments_join_prs": values(deployments, "pr_id") <= values(prs, "pr_id"),
        "incidents_join_tickets": values(incidents, "ticket_id") <= values(tickets, "ticket_id"),
        "health_join_accounts": values(health, "account_id") <= values(accounts, "account_id"),
    }
    result = {
        "valid": all(checks.values()),
        "checks": checks,
        "row_counts": {
            "accounts": len(accounts),
            "services": len(services),
            "support_tickets": len(tickets),
            "slack_threads": len(threads),
            "jira_tasks": len(tasks),
            "pull_requests": len(prs),
            "deployments": len(deployments),
            "incidents": len(incidents),
            "account_health_daily": len(health),
        },
    }
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
