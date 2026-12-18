# Autonomous Systems B — Project Gantt

> A compact view of recorded completions and upcoming milestones. Generated from `TASK_LOG.md` and `milestones.csv`.

## At a glance

- **15 completed records** with dates recorded in the task log.
- **5 planned milestones**; none are marked as completed.
- Completed entries are plotted on their recorded completion dates, not as inferred work durations.

## Timeline

```mermaid
gantt
    title Autonomous Systems B
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    section Dataset and annotation preparation
    Sampling and dataset manifest :done, 2026-10-27, 1d
    Classes and annotation comparison :done, 2026-10-29, 1d
    annot_list_1 comparison and samples :done, 2026-10-29, 1d
    annot_list_2 comparison and samples :done, 2026-10-29, 1d
    Individual annotation samples :done, 2026-11-01, 1d
    Dataset validation and documentation :done, 2026-11-06, 1d

    section Autonomous system scenarios
    SC-01 Drone field survey :done, 2026-11-23, 1d
    SC-02 Task coordination :done, 2026-11-20, 1d
    SC-03 Communication recovery :done, 2026-11-20, 1d

    section AI pipeline and model evaluation
    Dataset preparation and baseline training :done, 2026-11-27, 1d
    Cross-scenario review and traceability :done, 2026-11-27, 1d
    U-Net training and evaluation :done, 2026-11-27, 1d
    Additional image annotation :done, 2026-12-15, 1d
    Dataset V2 compilation :done, 2026-12-16, 1d
    Model fine-tuning and inference tests :done, 2026-12-17, 1d

    section Planned milestones
    Automated labelling pipeline :2026-11-24, 2026-12-11
    Vehicle and DL integration :2026-12-01, 2026-12-18
    Competition demo rehearsal :milestone, 2026-12-19, 0d
    Final scientific documentation :2027-01-01, 2027-01-31
    Final review and submission :2027-01-01, 2027-01-31
```

## Schedule details

| Task | Date / window | Status | Source / note |
|---|---|---|---|
| Work package A: Sampling, observations, and manifest | 2026-10-27 | done | Task 1 |
| Work package B: Classes, annotations, and tool comparison table | 2026-10-29 | done | Task 1 |
| Work package C: annot_list_1, annotation comparison script and images, individual annotation samples | 2026-10-29 | done | Task 1 |
| Work package C: annot_list_2, annotation comparison table, individual annotation samples | 2026-10-29 | done | Task 1 |
| Individual annotation samples | 2026-11-01 | done | Task 1 |
| Work package D: Dataset validation notebook, class ID mask conversion, validation results, class distribution and source recording tables, segmentation overlays, dataset manifest, and documentation | 2026-11-06 | done | Task 1 |
| SC 01: Field Survey and Weed Detection using a Drone, UPPAAL and SysML | 2026-11-23 | done | Task 2 |
| SC 02: Task Coordination and Weed Removal | 2026-11-20 | done | Task 2 |
| SC 03: Communication Failure | 2026-11-20 | done | Task 2 |
| Dataset preparation, Dataset.zip, DeepLabV3+ and ResNet50 training | 2026-11-27 | done | Task 3 |
| Cross-scenario integration review, traceability, use-case completeness validation and verification | 2026-11-27 | done | Task 3 |
| U-Net model training and evaluation with ResNet | 2026-11-27 | done | Task 3 |
| Additional image annotation and inspection for model training | 2026-12-15 | done | Task 3 |
| Dataset compilation, Dataset-v2.zip | 2026-12-16 | done | Task 3 |
| Model update, fine-tuning, evaluation, and inference testing | 2026-12-17 | done | Task 3 |
| Automated labelling and learning pipeline | 2026-11-24 → 2026-12-11 | planned | Training is recorded as completed; pipeline integration is not separately confirmed |
| Integrated coordinated autonomous vehicles and DL | 2026-12-01 → 2026-12-18 | planned | Professor milestone planning; confirm actual integration status |
| Competition demo preparation and rehearsal | 2026-12-19 | planned | Rehearsal target |
| Final scientific documentation | 2027-01-01 → 2027-01-31 | planned | January planning window; exact date not confirmed |
| Final review packaging submission | 2027-01-01 → 2027-01-31 | planned | January planning window; official submission date not confirmed |

## Reading the chart

- **Completed:** dates are completion dates recorded in `TASK_LOG.md`; they do not represent task start dates or durations.
- **Planned:** date ranges come from `milestones.csv` and remain planning windows unless a note identifies an official deadline.
- **Evidence:** completion status is only inferred from a dated task-log entry. Planned milestones are never promoted automatically.
- **Ownership:** individual assignments remain in `TASK_LOG.md` rather than being repeated in the timeline.

Update `TASK_LOG.md` or `milestones.csv`, then regenerate this file with `python documentation/project_management/generate_gantt.py`.
