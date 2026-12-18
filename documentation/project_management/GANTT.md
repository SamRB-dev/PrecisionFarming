# Autonomous Systems B — Project Gantt

> One continuous timeline grouped by the three work packages in `TASK_LOG.md`. Short chart labels prevent collisions; the detailed register preserves the original task records.

## At a glance

- **15 completed task records** across three work packages.
- **2 completed milestones:** competition demonstration and agile team review.
- **4 planned milestones** remain in the project plan.
- Completed task markers show recorded completion dates only; task durations are not inferred.

## Project timeline

```mermaid
gantt
    title Autonomous Systems B — project timeline
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    section Task 1
    T1-A — Sampling and manifest :milestone, 2026-10-27, 0d
    T1-B — Classes and annotations :milestone, 2026-10-29, 0d
    T1-C1 — annot_list_1 comparison :milestone, 2026-10-29, 0d
    T1-C2 — annot_list_2 comparison :milestone, 2026-10-29, 0d
    T1-C3 — Individual annotation samples :milestone, 2026-11-01, 0d
    T1-D — Dataset validation and documentation :milestone, 2026-11-06, 0d

    section Task 2
    SC-01 — Field survey and weed detection :milestone, 2026-11-23, 0d
    SC-02 — Task coordination and weed removal :milestone, 2026-11-20, 0d
    SC-03 — Communication failure :milestone, 2026-11-20, 0d

    section Task 3
    T3-A — Dataset and baseline training :milestone, 2026-11-27, 0d
    T3-B — Cross-scenario review and traceability :milestone, 2026-11-27, 0d
    T3-C — U-Net training and evaluation :milestone, 2026-11-27, 0d
    T3-D — Additional image annotation :milestone, 2026-12-15, 0d
    T3-E — Dataset-v2 compilation :milestone, 2026-12-16, 0d
    T3-F — Model update and inference testing :milestone, 2026-12-17, 0d

    section Completed milestones
    Competition demo completed :milestone, 2026-12-18, 0d
    Agile team review completed :milestone, 2026-12-18, 0d

    section Planned milestones
    Automated labelling pipeline :2026-11-24, 2026-12-11
    Vehicle and DL integration :2026-12-01, 2026-12-18
    Final scientific documentation :2027-01-01, 2027-01-31
    Final review and packaging submission :2027-01-01, 2027-01-31
```

## Detailed task register

| ID | Work package | Task (as recorded) | Owner | Date completed | Deadline | Status |
|---|---|---|---|---|---|---|
| T1-A | Task 1 | Work package A: Sampling, observations, and manifest | Sadim Rahman Badhan | 2026-10-27 | 29 Oct 2026 | Completed |
| T1-B | Task 1 | Work package B: Classes, annotations, and tool comparison table | Md Arman Zaid Efty | 2026-10-29 | 29 Oct 2026 | Completed |
| T1-C1 | Task 1 | Work package C: `annot_list_1`, annotation comparison script and images, individual annotation samples | Sadim Rahman Badhan | 2026-10-29 | 29 Oct 2026 | Completed |
| T1-C2 | Task 1 | Work package C: `annot_list_2`, annotation comparison table, individual annotation samples | Md Arman Zaid Efty | 2026-10-29 | 29 Oct 2026 | Completed |
| T1-C3 | Task 1 | Individual annotation samples | Oyemade Oluwasholape Daniel | 2026-11-01 | 29 Oct 2026 | Completed |
| T1-D | Task 1 | Work package D: Dataset validation notebook, class ID mask conversion, validation results, class distribution and source recording tables, segmentation overlays, dataset manifest, and documentation | Md Arman Zaid Efty | 2026-11-06 | 29 Oct 2026 | Completed |
| SC-01 | Task 2: Scenario based task | SC 01: Field Survey and Weed Detection using a Drone, UPPAAL and SysML | Sadim Rahman Badhan | 2026-11-23 | Before Christmas | Completed |
| SC-02 | Task 2: Scenario based task | SC 02: Task Coordination and Weed Removal | Oyemade Oluwasholape Daniel | 2026-11-20 | Before Christmas | Completed |
| SC-03 | Task 2: Scenario based task | SC 03: Communication Failure | Md Arman Zaid Efty | 2026-11-20 | Before Christmas | Completed |
| T3-A | Task 3: Auto labelling and segmentation | Dataset preparation, `Dataset.zip`, DeepLabV3+ and ResNet50 training | Sadim Rahman Badhan | 2026-11-27 | 30 Nov 2026 | Completed |
| T3-B | Task 3: Auto labelling and segmentation | Cross scenario integration review, traceability, use case completeness validation and verification | Oyemade Oluwasholape Daniel | 2026-11-27 | 30 Nov 2026 | Completed |
| T3-C | Task 3: Auto labelling and segmentation | U Net model training and evaluation with ResNet | Md Arman Zaid Efty | 2026-11-27 | 30 Nov 2026 | Completed |
| T3-D | Task 3: Auto labelling and segmentation | Additional image annotation and inspection for model training | Oyemade Oluwasholape Daniel | 2026-12-15 | Before Christmas | Completed |
| T3-E | Task 3: Auto labelling and segmentation | Dataset compilation, `Dataset-v2.zip` | Sadim Rahman Badhan | 2026-12-16 | Before Christmas | Completed |
| T3-F | Task 3: Auto labelling and segmentation | Model update, fine tuning, evaluation, and inference testing | Md Arman Zaid Efty | 2026-12-17 | Before Christmas | Completed |

## Milestone register

| Milestone | Start | End | Status | Notes |
|---|---|---|---|---|
| Automated labelling and learning pipeline | 2026-11-24 | 2026-12-11 | Planned | Training work is recorded as completed; pipeline integration is not separately confirmed |
| Integrated coordinated autonomous vehicles and DL | 2026-12-01 | 2026-12-18 | Planned | Professor milestone planning; confirm actual integration status in final review |
| Competition demonstration and rehearsal | 2026-12-18 | 2026-12-18 | Completed | Demonstration completed on 18 December 2026 |
| Agile team review | 2026-12-18 | 2026-12-18 | Completed | Team review completed on 18 December 2026 |
| Final scientific documentation | 2027-01-01 | 2027-01-31 | Planned | January 2027 planning window; exact dates are not confirmed |
| Final review and packaging submission | 2027-01-01 | 2027-01-31 | Planned | January 2027 planning window; official submission date is not confirmed |

## How to read this timeline

- **Task 1, Task 2, and Task 3** are the work-package headings from `TASK_LOG.md`.
- **Short chart labels** improve readability; the detailed register retains the exact task descriptions, owners, completion dates, and deadlines.
- **Completed task markers** indicate recorded completion dates only; they do not imply task duration or dependency order.
- **Milestone status** is maintained in `milestones.csv` and reflected in both the chart and this register.
- **Source of truth:** update `TASK_LOG.md` and `milestones.csv`, then run `python documentation/project_management/generate_gantt.py`.
