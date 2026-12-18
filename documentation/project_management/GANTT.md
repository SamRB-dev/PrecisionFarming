# Autonomous Systems B — Project Gantt

> Full task-level timeline generated from `TASK_LOG.md` and `milestones.csv`. Task names and deadlines are retained from the source records.

## At a glance

- **15 completed tasks** with recorded completion dates.
- **5 planned milestones**; these remain separate from completed work.
- Completed tasks are shown as date markers because the task log records completion dates, not start dates or durations.

## Timeline

```mermaid
gantt
    title Autonomous Systems B — task-level schedule
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    section Task 1 — Dataset and annotation preparation
    Work package A  Sampling observations and manifest :done, 2026-10-27, 1d
    Work package B  Classes annotations and tool comparison table :done, 2026-10-29, 1d
    Work package C  annot_list_1 annotation comparison script and images individual annotation samples :done, 2026-10-29, 1d
    Work package C  annot_list_2 annotation comparison table individual annotation samples :done, 2026-10-29, 1d
    Individual annotation samples :done, 2026-11-01, 1d
    Work package D  Dataset validation notebook class ID mask conversion validation results class distribution and source recording tables segmentation overlays dataset manifest and documentation :done, 2026-11-06, 1d

    section Task 2 — Scenario-based system modelling
    SC 01  Field Survey and Weed Detection using a Drone UPPAAL and SysML :done, 2026-11-23, 1d
    SC 02  Task Coordination and Weed Removal :done, 2026-11-20, 1d
    SC 03  Communication Failure :done, 2026-11-20, 1d

    section Task 3 — Auto-labelling and segmentation
    Dataset preparation Dataset.zip DeepLabV3+ and ResNet50 training :done, 2026-11-27, 1d
    Cross scenario integration review traceability use case completeness validation and verification :done, 2026-11-27, 1d
    U Net model training and evaluation with ResNet :done, 2026-11-27, 1d
    Additional image annotation and inspection for model training :done, 2026-12-15, 1d
    Dataset compilation Dataset-v2.zip :done, 2026-12-16, 1d
    Model update fine tuning evaluation and inference testing :done, 2026-12-17, 1d

    section Planned milestones
    Automated labelling and learning pipeline :2026-11-24, 2026-12-11
    Integrated coordinated autonomous vehicles and DL :2026-12-01, 2026-12-18
    Competition demonstration preparation and rehearsal :milestone, 2026-12-19, 0d
    Final scientific documentation :2027-01-01, 2027-01-31
    Final review and packaging submission :2027-01-01, 2027-01-31
```

## Full task log

| Work package | Task (as recorded) | Date completed | Deadline | Status |
|---|---|---|---|---|
| Task 1 | Work package A: Sampling, observations, and manifest | 2026-10-27 | 29 Oct 2026 | done |
| Task 1 | Work package B: Classes, annotations, and tool comparison table | 2026-10-29 | 29 Oct 2026 | done |
| Task 1 | Work package C: `annot_list_1`, annotation comparison script and images, individual annotation samples | 2026-10-29 | 29 Oct 2026 | done |
| Task 1 | Work package C: `annot_list_2`, annotation comparison table, individual annotation samples | 2026-10-29 | 29 Oct 2026 | done |
| Task 1 | Individual annotation samples | 2026-11-01 | 29 Oct 2026 | done |
| Task 1 | Work package D: Dataset validation notebook, class ID mask conversion, validation results, class distribution and source recording tables, segmentation overlays, dataset manifest, and documentation | 2026-11-06 | 29 Oct 2026 | done |
| Task 2: Scenario based task | SC 01: Field Survey and Weed Detection using a Drone, UPPAAL and SysML | 2026-11-23 | Before Christmas | done |
| Task 2: Scenario based task | SC 02: Task Coordination and Weed Removal | 2026-11-20 | Before Christmas | done |
| Task 2: Scenario based task | SC 03: Communication Failure | 2026-11-20 | Before Christmas | done |
| Task 3: Auto labelling and segmentation | Dataset preparation, `Dataset.zip`, DeepLabV3+ and ResNet50 training | 2026-11-27 | 30 Nov 2026 | done |
| Task 3: Auto labelling and segmentation | Cross scenario integration review, traceability, use case completeness validation and verification | 2026-11-27 | 30 Nov 2026 | done |
| Task 3: Auto labelling and segmentation | U Net model training and evaluation with ResNet | 2026-11-27 | 30 Nov 2026 | done |
| Task 3: Auto labelling and segmentation | Additional image annotation and inspection for model training | 2026-12-15 | Before Christmas | done |
| Task 3: Auto labelling and segmentation | Dataset compilation, `Dataset-v2.zip` | 2026-12-16 | Before Christmas | done |
| Task 3: Auto labelling and segmentation | Model update, fine tuning, evaluation, and inference testing | 2026-12-17 | Before Christmas | done |

## Planned milestones

| Milestone | Target window | Status | Notes |
|---|---|---|---|
| Automated labelling and learning pipeline | 2026-11-24 → 2026-12-11 | planned | Training work is recorded as completed; pipeline integration is not separately confirmed |
| Integrated coordinated autonomous vehicles and DL | 2026-12-01 → 2026-12-18 | planned | Professor milestone planning; confirm actual integration status in final review |
| Competition demo preparation and rehearsal | 2026-12-19 | planned | Preparation and rehearsal target is 19 December 2026 |
| Final scientific documentation | 2027-01-01 → 2027-01-31 | planned | January 2027 planning window; exact dates are not confirmed |
| Final review packaging submission | 2027-01-01 → 2027-01-31 | planned | January 2027 planning window; official submission date is not confirmed |

## Reading the chart

- **Completed tasks:** each marker represents the recorded completion date. The task log does not provide start dates, so no task duration is inferred.
- **Deadlines:** the full task-log deadline wording is reproduced in the table. Relative deadlines such as “Before Christmas” are not converted into invented dates.
- **Planned milestones:** dates and notes come from `milestones.csv`; they are not marked as completed.
- **Source of truth:** update `TASK_LOG.md` for completed work and `milestones.csv` for planned milestones, then regenerate this file with `python documentation/project_management/generate_gantt.py`.
