![Precision Farming: Autonomous Farming System](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=30&pause=900&color=2F855A&center=true&vCenter=true&width=1000&lines=Precision+Farming%3A+Autonomous+Farming+System)

We are building an autonomous farming system that combines aerial field inspection, deep learning based weed detection, coordinated task planning, and autonomous ground vehicle operation.

We use a drone to survey the field, detect and geolocate suspected weeds, and send observations to a control station. We coordinate treatment tasks and use an autonomous tractor to carry out weed removal while accounting for safety and communication recovery.

## Project status

Our next milestone is competition demonstration preparation and rehearsal on **19 December 2026**. We plan to complete the final scientific documentation and final review and packaging during **January 2027**. The January dates are planning windows, not confirmed submission dates.

## Repository structure

| Directory | Contents |
|---|---|
| `.github/` | GitHub Actions workflows and repository automation. |
| `Final_Model/` | Final U Net inference notebooks, model configuration, weights, dataset split, and results. |
| `data/` | Selected field images, dataset samples, and annotation exports. |
| `documentation/` | Lab guide, task log, SysML and UPPAAL scenario models, research papers, and project planning. |
| `experiments/` | CVAT and Label Studio exports, annotation comparisons, and evaluation results. |
| `notebooks/` | Dataset analysis, annotation, segmentation training, and model experiments. |
| `utils/` | Dataset, annotation comparison, and evaluation utilities. |

## Project timeline

The chart below is also maintained in [the project Gantt file](documentation/project_management/GANTT.md).

```mermaid
gantt
    title Precision Farming project schedule
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    Work package A: sampling observations and manifest :done, 2026-10-27, 2026-10-27
    Work package B: classes annotations and comparison :done, 2026-10-29, 2026-10-29
    Work package C: annotation set 1 :done, 2026-10-29, 2026-10-29
    Work package C: annotation set 2 :done, 2026-10-29, 2026-10-29
    Individual annotation samples :done, 2026-11-01, 2026-11-01
    Work package D: dataset validation and audit :done, 2026-11-06, 2026-11-06
    Scenario 1: field survey and weed detection :done, 2026-11-23, 2026-11-23
    Scenario 2: task coordination and weed removal :done, 2026-11-20, 2026-11-20
    Scenario 3: communication failure :done, 2026-11-20, 2026-11-20
    Dataset preparation and DeepLabV3 training :done, 2026-11-27, 2026-11-27
    Cross scenario integration and verification :done, 2026-11-27, 2026-11-27
    U Net training and evaluation :done, 2026-11-27, 2026-11-27
    Additional image annotation :done, 2026-12-15, 2026-12-15
    Dataset version 2 compilation :done, 2026-12-16, 2026-12-16
    Model update and inference testing :done, 2026-12-17, 2026-12-17
    Automated labelling and learning pipeline :2026-11-24, 2026-12-11
    Integrated autonomous vehicles and deep learning :2026-12-01, 2026-12-18
    Competition demo preparation and rehearsal :2026-12-19, 2026-12-19
    Final scientific documentation :2027-01-01, 2027-01-31
    Final review and packaging submission :2027-01-01, 2027-01-31
```

## Contributors

| Author | GitHub |
|---|---|
| Sadim Rahman Badhan | [@SamRB-dev](https://github.com/SamRB-dev) |
| Md Arman Zaid Efty | [@Azefty](https://github.com/Azefty) |
| Oyemade Oluwasholape Daniel | [@Oluwasholape](https://github.com/Oluwasholape) |

## Git commit distribution

The pie chart shows commits authored by the three human contributors on the repository's `main` branch. The snapshot contains **239 commits** in total. We exclude **37 GitHub Actions automation commits** from the contributor comparison, leaving **202 human authored commits**.

```mermaid
pie showData
    title Human authored commits on main
    "Sadim Rahman Badhan (@SamRB-dev)" : 160
    "Md Arman Zaid Efty (@Azefty)" : 27
    "Oyemade Oluwasholape Daniel (@Oluwasholape)" : 15
```

Commit counts measure repository activity, not task quality or project contribution.

## Key documents

| Document | Purpose |
|---|---|
| [Three scenario modelling guide](documentation/ADAS_Lab02_Updated_Scenario_Guide.md) | System requirements, scenarios, and verification guidance. |
| [Task log](documentation/TASK_LOG.md) | Completed work, recorded dates, and upcoming milestones. |
| [Project Gantt](documentation/project_management/GANTT.md) | Detailed project schedule. |
| [Milestone schedule](documentation/project_management/milestones.csv) | Source data for planned milestones. |
| [System modelling index](documentation/system_modelling/README.md) | Scenario models and verification artefacts. |
| [Contribution guide](contribution.md) | Repository contribution workflow. |

We keep selected samples and project artefacts in this repository. The complete course dataset may be hosted separately. See [data/README.md](data/README.md) for access information.
