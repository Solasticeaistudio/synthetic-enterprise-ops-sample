# Example Agent Tasks

These tasks are designed to test whether an AI system can follow evidence across
multiple enterprise systems.

## Task 1: Customer Escalation Root Cause

Find the highest-risk support escalation, identify the linked account, related
service, engineering task, pull request, deployment, and current account-health
impact. Return an evidence-backed summary with IDs.

## Task 2: Incident Follow-Up Readiness

List open incident follow-up tasks that are linked to customer-visible services.
Group by owner team and recommend which task should be handled first.

## Task 3: Renewal Risk Explanation

Identify accounts with declining health scores and active support escalations.
Explain the likely operating causes using tickets, incidents, and project status.

## Task 4: Engineering Load Analysis

Find engineering teams with active incidents, overdue tasks, and recent
deployments. Summarize operational pressure and suggest one dashboard metric.

## Task 5: Audit-Friendly Recommendation

Produce a recommendation for leadership on which workflow needs intervention.
Every claim must cite at least one table name and record ID.
