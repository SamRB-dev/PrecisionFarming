# Autonomous Systems B — Project Gantt

> Each work package has its own chart. The phase heading sits above its task rows, so labels are not competing with Mermaid section labels.

## At a glance

- **15 completed task records** across three work packages.
- **5 planned milestones** shown in a separate chart.
- Completed tasks are date markers because the task log records completion dates, not start dates or durations.

## Completed work

### Task 1 — Dataset and annotation preparation

```mermaid
gantt
    title Task 1 — Dataset and annotation preparation
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    Sampling, observations and manifest :milestone, 2026-10-27, 0d
    Classes, annotations and tool comparison :milestone, 2026-10-29, 0d
    annot_list_1 comparison script, images and samples :milestone, 2026-10-29, 0d
    annot_list_2 comparison table and samples :milestone, 2026-10-29, 0d
    Individual annotation samples :milestone, 2026-11-01, 0d
    Dataset validation and documentation :milestone, 2026-11-06, 0d
```

### Task 2 — Scenario-based system modelling

```mermaid
gantt
    title Task 2 — Scenario-based system modelling
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    Field survey and weed detection using drone, UPPAAL and SysML :milestone, 2026-11-23, 0d
    Task coordination and weed removal :milestone, 2026-11-20, 0d
    Communication failure :milestone, 2026-11-20, 0d
```

### Task 3 — Auto-labelling and segmentation

```mermaid
gantt
    title Task 3 — Auto-labelling and segmentation
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    Dataset preparation, DeepLabV3+ and ResNet50 training :milestone, 2026-11-27, 0d
    Cross-scenario review, traceability and verification :milestone, 2026-11-27, 0d
    U-Net training and evaluation with ResNet :milestone, 2026-11-27, 0d
    Additional image annotation and inspection :milestone, 2026-12-15, 0d
    Dataset-v2 compilation :milestone, 2026-12-16, 0d
    Model update, fine-tuning, evaluation and inference testing :milestone, 2026-12-17, 0d
```

### Planned milestones

```mermaid
gantt
    title Planned project milestones
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off

    Automated labelling and learning pipeline :2026-11-24, 2026-12-11
    Integrated coordinated autonomous vehicles and deep learning :2026-12-01, 2026-12-18
    Competition demonstration preparation and rehearsal :milestone, 2026-12-19, 0d
    Final scientific documentation :2027-01-01, 2027-01-31
    Final review and packaging submission :2027-01-01, 2027-01-31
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

## Planned milestone register

| Milestone | Target window | Status | Notes |
|---|---|---|---|
| Automated labelling and learning pipeline | 2026-11-24 → 2026-12-11 | planned | Training work is recorded as completed; pipeline integration is not separately confirmed |
| Integrated coordinated autonomous vehicles and DL | 2026-12-01 → 2026-12-18 | planned | Professor milestone planning; confirm actual integration status in final review |
| Competition demo preparation and rehearsal | 2026-12-19 | planned | Preparation and rehearsal target is 19 December 2026 |
| Final scientific documentation | 2027-01-01 → 2027-01-31 | planned | January 2027 planning window; exact dates are not confirmed |
| Final review packaging submission | 2027-01-01 → 2027-01-31 | planned | January 2027 planning window; official submission date is not confirmed |

## How to read this timeline

- **Separate charts** put each phase heading above its own task rows, avoiding overlap between phase labels and task labels.
- **Task IDs** link chart entries to the detailed register; full task descriptions, owners, completion dates, and deadlines remain available below.
- **Completed markers** indicate recorded completion dates only; they do not imply task duration or dependency order.
- **Planned milestones** remain planned until the source milestone CSV is updated.
- **Source of truth:** update the task log or milestone CSV, then run `python documentation/project_management/generate_gantt.py`.
