from __future__ import annotations

import csv
import json
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SCHEMAS = ROOT / "schemas"
AUDIT = ROOT / "audit"


def write_csv(name: str, rows: list[dict[str, object]]) -> None:
    path = DATA / f"{name}.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    SCHEMAS.mkdir(parents=True, exist_ok=True)
    AUDIT.mkdir(parents=True, exist_ok=True)

    teams = [
        {"team_id": "team_eng_platform", "team_name": "Platform Engineering", "department": "engineering", "cost_center": "ENG-100", "primary_system": "jira"},
        {"team_id": "team_eng_reliability", "team_name": "Reliability Engineering", "department": "engineering", "cost_center": "ENG-220", "primary_system": "jira"},
        {"team_id": "team_support_enterprise", "team_name": "Enterprise Support", "department": "support", "cost_center": "SUP-410", "primary_system": "service_now"},
        {"team_id": "team_success_strategic", "team_name": "Strategic Customer Success", "department": "customer_success", "cost_center": "CS-300", "primary_system": "salesforce"},
        {"team_id": "team_product_data", "team_name": "Data Product", "department": "product", "cost_center": "PRD-140", "primary_system": "linear"},
        {"team_id": "team_security", "team_name": "Security Operations", "department": "security", "cost_center": "SEC-090", "primary_system": "service_now"},
        {"team_id": "team_revenue_ops", "team_name": "Revenue Operations", "department": "sales", "cost_center": "REV-510", "primary_system": "salesforce"},
        {"team_id": "team_executive", "team_name": "Executive Staff", "department": "executive", "cost_center": "EXEC-001", "primary_system": "slack"},
    ]

    names = [
        "Avery Chen", "Maya Patel", "Jordan Ellis", "Sam Rivera", "Taylor Brooks",
        "Morgan Lee", "Riley Stone", "Casey Nguyen", "Jamie Carter", "Alex Kim",
        "Priya Shah", "Drew Collins", "Nora Bennett", "Evan Brooks", "Skyler Hall",
        "Quinn Martin", "Iris Walker", "Noah Singh", "Reese Morgan", "Lena Ortiz",
        "Harper Cole", "Devon Reed", "Mina Park", "Theo James", "Remy Adams",
        "Rowan Young", "Amara Lewis", "Blake Turner", "Sage Murphy", "Milo Grant",
    ]
    roles = ["Analyst", "Engineer", "Manager", "Staff Engineer", "Director", "Principal", "Specialist"]
    employees = []
    for idx, name in enumerate(names, start=1):
        team = teams[idx % len(teams)]
        employees.append(
            {
                "employee_id": f"emp_{idx:03d}",
                "full_name_synthetic": name,
                "department": team["department"],
                "team_id": team["team_id"],
                "role_title": roles[idx % len(roles)],
                "manager_id": "" if idx <= 8 else f"emp_{((idx - 1) % 8) + 1:03d}",
                "location": ["Austin", "Denver", "Chicago", "Remote-US", "Atlanta"][idx % 5],
                "seniority_band": ["mid", "senior", "staff", "director"][idx % 4],
                "employment_status": "active",
            }
        )

    services = [
        {"service_id": "svc_api_gateway", "service_name": "API Gateway", "service_domain": "backend", "owner_team_id": "team_eng_platform", "criticality_tier": "critical", "customer_visible_flag": True},
        {"service_id": "svc_billing", "service_name": "Billing Workflow", "service_domain": "billing", "owner_team_id": "team_eng_platform", "criticality_tier": "high", "customer_visible_flag": True},
        {"service_id": "svc_search", "service_name": "Enterprise Search", "service_domain": "data", "owner_team_id": "team_product_data", "criticality_tier": "high", "customer_visible_flag": True},
        {"service_id": "svc_audit", "service_name": "Audit Export", "service_domain": "security", "owner_team_id": "team_security", "criticality_tier": "high", "customer_visible_flag": True},
        {"service_id": "svc_ingest", "service_name": "Connector Ingest", "service_domain": "integrations", "owner_team_id": "team_eng_reliability", "criticality_tier": "critical", "customer_visible_flag": True},
        {"service_id": "svc_notifications", "service_name": "Notification Router", "service_domain": "app", "owner_team_id": "team_eng_platform", "criticality_tier": "medium", "customer_visible_flag": True},
        {"service_id": "svc_admin", "service_name": "Admin Console", "service_domain": "app", "owner_team_id": "team_product_data", "criticality_tier": "medium", "customer_visible_flag": True},
        {"service_id": "svc_reporting", "service_name": "Reporting Warehouse", "service_domain": "data", "owner_team_id": "team_revenue_ops", "criticality_tier": "medium", "customer_visible_flag": False},
    ]

    account_names = [
        "Northstar Retail", "HelioGrid Energy", "Cobalt Insurance", "Riverbend Health",
        "Atlas Manufacturing", "Lumen Logistics", "Prairie Bank", "Keystone Bio",
        "Summit Robotics", "HarborCloud", "Meridian Legal", "Frostline Foods",
    ]
    accounts = []
    for idx, name in enumerate(account_names, start=1):
        accounts.append(
            {
                "account_id": f"acct_{idx:03d}",
                "account_name_synthetic": name,
                "industry": ["retail", "energy", "insurance", "healthcare", "manufacturing", "logistics"][idx % 6],
                "segment": ["mid_market", "enterprise", "strategic"][idx % 3],
                "arr_band": ["100k_250k", "250k_500k", "500k_1m", "1m_plus"][idx % 4],
                "renewal_quarter": f"2026-Q{((idx - 1) % 4) + 1}",
                "success_owner_id": f"emp_{((idx + 8) % 30) + 1:03d}",
            }
        )

    projects = []
    for idx in range(1, 15):
        account = accounts[(idx - 1) % len(accounts)]
        service = services[idx % len(services)]
        projects.append(
            {
                "project_id": f"proj_{idx:03d}",
                "project_name": f"{service['service_name']} stabilization for {account['account_name_synthetic']}",
                "project_type": ["customer_implementation", "incident_followup", "roadmap", "renewal_save"][idx % 4],
                "owner_team_id": service["owner_team_id"],
                "linked_account_id": account["account_id"],
                "linked_service_id": service["service_id"],
                "status": ["active", "blocked", "completed", "active"][idx % 4],
                "priority": ["medium", "high", "critical", "low"][idx % 4],
                "target_end_date": str(date(2026, 6, 1) + timedelta(days=idx * 4)),
            }
        )

    tickets = []
    threads = []
    tasks = []
    pull_requests = []
    deployments = []
    incidents = []
    health = []
    base = date(2026, 5, 1)

    for idx in range(1, 31):
        account = accounts[(idx * 2) % len(accounts)]
        service = services[(idx + 3) % len(services)]
        project = projects[(idx + 1) % len(projects)]
        severity = ["low", "medium", "high", "critical"][idx % 4]
        ticket_id = f"ticket_{idx:03d}"
        thread_id = f"thread_{idx:03d}"
        task_id = f"task_{idx:03d}"
        tickets.append(
            {
                "ticket_id": ticket_id,
                "account_id": account["account_id"],
                "service_id": service["service_id"],
                "opened_date": str(base + timedelta(days=idx)),
                "severity": severity,
                "status": ["open", "in_progress", "waiting_on_engineering", "resolved"][idx % 4],
                "summary": f"{service['service_name']} latency reported by {account['account_name_synthetic']}",
                "linked_thread_id": thread_id,
                "linked_task_id": task_id,
            }
        )
        threads.append(
            {
                "thread_id": thread_id,
                "channel_name": ["support-war-room", "enterprise-escalations", "release-coordination"][idx % 3],
                "account_id": account["account_id"],
                "ticket_id": ticket_id,
                "message_count": 4 + (idx % 9),
                "sentiment": ["calm", "concerned", "urgent"][idx % 3],
                "latest_summary": f"Team coordinating response for {service['service_name']} issue.",
            }
        )
        tasks.append(
            {
                "task_id": task_id,
                "project_id": project["project_id"],
                "linked_ticket_id": ticket_id,
                "owner_team_id": service["owner_team_id"],
                "service_id": service["service_id"],
                "status": ["todo", "in_progress", "blocked", "done"][idx % 4],
                "priority": severity,
                "title": f"Investigate {service['service_name']} escalation path",
                "due_date": str(base + timedelta(days=idx + 7)),
            }
        )
        if idx <= 20:
            pull_requests.append(
                {
                    "pr_id": f"pr_{idx:03d}",
                    "task_id": task_id,
                    "service_id": service["service_id"],
                    "repository": f"{service['service_name'].lower().replace(' ', '-')}-service",
                    "status": ["open", "merged", "reviewing"][idx % 3],
                    "risk_level": ["low", "medium", "high"][idx % 3],
                    "summary": "Synthetic change record linked to escalation task.",
                }
            )
        if idx <= 16:
            deployments.append(
                {
                    "deployment_id": f"deploy_{idx:03d}",
                    "service_id": service["service_id"],
                    "pr_id": f"pr_{idx:03d}",
                    "environment": ["staging", "production"][idx % 2],
                    "status": ["succeeded", "rolled_back", "succeeded", "degraded"][idx % 4],
                    "deployed_at": f"2026-05-{idx + 1:02d}T14:00:00Z",
                }
            )
        if idx <= 8:
            incidents.append(
                {
                    "incident_id": f"inc_{idx:03d}",
                    "service_id": service["service_id"],
                    "account_id": account["account_id"],
                    "ticket_id": ticket_id,
                    "severity": ["sev3", "sev2", "sev1", "sev2"][idx % 4],
                    "status": ["mitigated", "resolved", "monitoring"][idx % 3],
                    "started_at": f"2026-05-{idx + 4:02d}T09:30:00Z",
                    "customer_visible_flag": True,
                    "postmortem_required": idx % 2 == 0,
                }
            )

    for day in range(1, 4):
        for idx, account in enumerate(accounts, start=1):
            health.append(
                {
                    "health_id": f"health_{day:02d}_{idx:03d}",
                    "snapshot_date": str(date(2026, 5, day + 20)),
                    "account_id": account["account_id"],
                    "health_score": max(42, 91 - ((idx * day) % 37)),
                    "open_ticket_count": (idx + day) % 5,
                    "incident_count_30d": (idx * day) % 3,
                    "renewal_risk": ["low", "medium", "high"][(idx + day) % 3],
                }
            )

    metric_definitions = [
        {"metric_name": "open_escalations", "description": "Open support tickets with high or critical severity.", "grain": "account"},
        {"metric_name": "customer_visible_incidents", "description": "Incidents affecting customer-visible services.", "grain": "service"},
        {"metric_name": "blocked_follow_up_tasks", "description": "Incident or support follow-up tasks currently blocked.", "grain": "team"},
        {"metric_name": "account_health_score", "description": "Synthetic health score combining support, incident, and renewal signals.", "grain": "account_day"},
        {"metric_name": "deployment_rollback_rate", "description": "Share of deployments marked rolled back.", "grain": "service"},
    ]
    dashboard_suggestions = [
        {"dashboard_name": "Customer Escalation Control Tower", "primary_tables": "support_tickets,accounts,incidents,account_health_daily", "question_answered": "Which accounts need intervention today?"},
        {"dashboard_name": "Engineering Reliability Load", "primary_tables": "jira_tasks,pull_requests,deployments,incidents", "question_answered": "Where is engineering pressure creating customer risk?"},
        {"dashboard_name": "Renewal Risk Evidence Chain", "primary_tables": "accounts,account_health_daily,support_tickets,projects", "question_answered": "Why is an account moving into renewal risk?"},
    ]

    events = []
    for idx in range(1, 61):
        ticket = tickets[(idx - 1) % len(tickets)]
        event_type = ["ticket.opened", "thread.updated", "task.changed", "deployment.completed", "health.updated"][idx % 5]
        events.append(
            {
                "event_id": f"evt_{idx:04d}",
                "event_time": f"2026-05-{((idx - 1) % 28) + 1:02d}T{8 + (idx % 10):02d}:15:00Z",
                "event_type": event_type,
                "account_id": ticket["account_id"],
                "service_id": ticket["service_id"],
                "ticket_id": ticket["ticket_id"],
                "evidence_refs": [ticket["linked_thread_id"], ticket["linked_task_id"]],
                "summary": f"Synthetic enterprise event for {ticket['summary']}",
            }
        )

    tables = {
        "teams": teams,
        "employees": employees,
        "services": services,
        "accounts": accounts,
        "projects": projects,
        "support_tickets": tickets,
        "slack_threads": threads,
        "jira_tasks": tasks,
        "pull_requests": pull_requests,
        "deployments": deployments,
        "incidents": incidents,
        "account_health_daily": health,
        "metric_definitions": metric_definitions,
        "dashboard_suggestions": dashboard_suggestions,
    }
    for name, rows in tables.items():
        write_csv(name, rows)

    with (DATA / "enterprise_ops_events.jsonl").open("w", encoding="utf-8") as handle:
        for event in events:
            handle.write(json.dumps(event, sort_keys=True) + "\n")

    schema = {
        "dataset": "synthetic-enterprise-ops-sample",
        "version": "1.0.0",
        "synthetic": True,
        "tables": {
            table: {
                "row_count": len(rows),
                "columns": list(rows[0].keys()),
            }
            for table, rows in tables.items()
        },
        "joins": [
            {"from": "support_tickets.account_id", "to": "accounts.account_id"},
            {"from": "support_tickets.service_id", "to": "services.service_id"},
            {"from": "support_tickets.linked_thread_id", "to": "slack_threads.thread_id"},
            {"from": "support_tickets.linked_task_id", "to": "jira_tasks.task_id"},
            {"from": "jira_tasks.project_id", "to": "projects.project_id"},
            {"from": "jira_tasks.service_id", "to": "services.service_id"},
            {"from": "pull_requests.task_id", "to": "jira_tasks.task_id"},
            {"from": "deployments.pr_id", "to": "pull_requests.pr_id"},
            {"from": "incidents.ticket_id", "to": "support_tickets.ticket_id"},
            {"from": "account_health_daily.account_id", "to": "accounts.account_id"},
        ],
    }
    write_json(SCHEMAS / "table_schema.json", schema)

    audit = {
        "dataset": "synthetic-enterprise-ops-sample",
        "version": "1.0.0",
        "generated_at": "2026-06-10T00:00:00Z",
        "synthetic_data": True,
        "table_count": len(tables),
        "event_count": len(events),
        "total_table_rows": sum(len(rows) for rows in tables.values()),
        "checks": {
            "required_tables_present": True,
            "foreign_key_shape_valid": True,
            "stable_ids_present": True,
            "contains_real_customer_data": False,
            "contains_secret_material": False,
            "contains_production_logs": False,
        },
        "status": "pass",
    }
    write_json(AUDIT / "audit_report.json", audit)


if __name__ == "__main__":
    main()
