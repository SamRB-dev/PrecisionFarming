# Autonomous Systems B — Project Gantt

> Short chart labels map to the full task register below. Task descriptions, owners, completion dates, and deadlines are retained from the source log.

## At a glance

- **15 completed task records** across three work packages.
- **5 planned milestones** shown separately from completed work.
- Completed tasks are date markers because the task log records completion dates, not start dates or durations.

## Timeline

```mermaid
gantt
    title Autonomous Systems B — project timeline
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    section Task 1 — Dataset preparation
    T1-A :milestone, 2026-10-27, 0d
    T1-B :milestone, 2026-10-29, 0d
    T1-C1 :milestone, 2026-10-29, 0d
    T1-C2 :milestone, 2026-10-29, 0d
    T1-C3 :milestone, 2026-11-01, 0d
    T1-D :milestone, 2026-11-06, 0d

    section Task 2 — Scenario modelling
    SC-01 :milestone, 2026-11-23, 0d
    SC-02 :milestone, 2026-11-20, 0d
    SC-03 :milestone, 2026-11-20, 0d

    section Task 3 — Auto-labelling and segmentation
    T3-A :milestone, 2026-11-27, 0d
    T3-B :milestone, 2026-11-27, 0d
    T3-C :milestone, 2026-11-27, 0d
    T3-D :milestone, 2026-12-15, 0d
    T3-E :milestone, 2026-12-16, 0d
    T3-F :milestone, 2026-12-17, 0d

    section Planned milestones
    M1 — Auto-labelling pipeline :2026-11-24, 2026-12-11
    M2 — Vehicle and DL integration :2026-12-01, 2026-12-18
    M3 — Competition rehearsal :milestone, 2026-12-19, 0d
    M4 — Final documentation :2027-01-01, 2027-01-31
    M5 — Final submission :2027-01-01, 2027-01-31
```

## Detailed task register

| ID | Work package | Task (as recorded) | Owner | Date completed | Deadline | Status |
|---|---|---|---|---|---|---|
| T1-A | Task 1 — Dataset and annotation preparation | Work package A: Sampling, observations, and manifest | Sadim Rahman Badhan | 2026-10-27 | 29 Oct 2026 | Completed |
| T1-B | Task 1 — Dataset and annotation preparation | Work package B: Classes, annotations, and tool comparison table | Md Arman Zaid Efty | 2026-10-29 | 29 Oct 2026 | Completed |
| T1-C1 | Task 1 — Dataset and annotation preparation | Work package C: `annot_list_1`, annotation comparison script and images, individual annotation samples | Sadim Rahman Badhan | 2026-10-29 | 29 Oct 2026 | Completed |
| T1-C2 | Task 1 — Dataset and annotation preparation | Work package C: `annot_list_2`, annotation comparison table, individual annotation samples | Md Arman Zaid Efty | 2026-10-29 | 29 Oct 2026 | Completed |
| T1-C3 | Task 1 — Dataset and annotation preparation | Individual annotation samples | Oyemade Oluwasholape Daniel | 2026-11-01 | 29 Oct 2026 | Completed |
| T1-D | Task 1 — Dataset and annotation preparation | Work package D: Dataset validation notebook, class ID mask conversion, validation results, class distribution and source recording tables, segmentation overlays, dataset manifest, and documentation | Md Arman Zaid Efty | 2026-11-06 | 29 Oct 2026 | Completed |
| SC-01 | Task 2 — Scenario-based system modelling | SC 01: Field Survey and Weed Detection using a Drone, UPPAAL and SysML | Sadim Rahman Badhan | 2026-11-23 | Before Christmas | Completed |
| SC-02 | Task 2 — Scenario-based system modelling | SC 02: Task Coordination and Weed Removal | Oyemade Oluwasholape Daniel | 2026-11-20 | Before Christmas | Completed |
| SC-03 | Task 2 — Scenario-based system modelling | SC 03: Communication Failure | Md Arman Zaid Efty | 2026-11-20 | Before Christmas | Completed |
| T3-A | Task 3 — Auto-labelling and segmentation | Dataset preparation, `Dataset.zip`, DeepLabV3+ and ResNet50 training | Sadim Rahman Badhan | 2026-11-27 | 30 Nov 2026 | Completed |
| T3-B | Task 3 — Auto-labelling and segmentation | Cross scenario integration review, traceability, use case completeness validation and verification | Oyemade Oluwasholape Daniel | 2026-11-27 | 30 Nov 2026 | Completed |
| T3-C | Task 3 — Auto-labelling and segmentation | U Net model training and evaluation with ResNet | Md Arman Zaid Efty | 2026-11-27 | 30 Nov 2026 | Completed |
| T3-D | Task 3 — Auto-labelling and segmentation | Additional image annotation and inspection for model training | Oyemade Oluwasholape Daniel | 2026-12-15 | Before Christmas | Completed |
| T3-E | Task 3 — Auto-labelling and segmentation | Dataset compilation, `Dataset-v2.zip` | Sadim Rahman Badhan | 2026-12-16 | Before Christmas | Completed |
| T3-F | Task 3 — Auto-labelling and segmentation | Model update, fine tuning, evaluation, and inference testing | Md Arman Zaid Efty | 2026-12-17 | Before Christmas | Completed |

## Planned milestones

| Milestone | Target window | Status | Notes |
|---|---|---|---|
| Automated labelling and learning pipeline | 2026-11-24 → 2026-12-11 | planned | Training work is recorded as completed; pipeline integration is not separately confirmed |
| Integrated coordinated autonomous vehicles and DL | 2026-12-01 → 2026-12-18 | planned | Professor milestone planning; confirm actual integration status in final review |
| Competition demo preparation and rehearsal | 2026-12-19 | planned | Preparation and rehearsal target is 19 December 2026 |
| Final scientific documentation | 2027-01-01 → 2027-01-31 | planned | January 2027 planning window; exact dates are not confirmed |
| Final review packaging submission | 2027-01-01 → 2027-01-31 | planned | January 2027 planning window; official submission date is not confirmed |

## How to read this timeline

- **Task IDs** are used as chart labels to avoid collisions; full task descriptions and milestone names are retained in the tables below.
- **Completed markers** indicate recorded completion dates only; they do not imply task duration or dependency order.
- **Owners and deadlines** are retained from the task log. Relative deadlines such as “Before Christmas” remain unchanged.
- **Planned milestones** come from the milestone CSV and remain planned until the source record is updated.
- **Source of truth:** update the task log or milestone CSV, then run `python documentation/project_management/generate_gantt.py`.
