# Precision Farming — Autonomous Systems B

Team repository for the **Autonomous Systems B (ASB)** precision-farming project at Hochschule Hamm-Lippstadt.

The project develops an autonomous agricultural weed-management workflow: a drone surveys a field, an AI detector identifies and geolocates suspected weeds, a control station coordinates removal tasks, and an autonomous tractor performs treatment while respecting safety and communication-recovery requirements.

## Project status

The repository contains the three scenario models and UPPAAL artefacts, project documentation, field-image annotation examples, and segmentation experiments. The task log records completion dates and the current state of work; the Gantt chart separates completed work from planned milestones.

The immediate project milestone is **competition demonstration preparation and rehearsal on 19 December 2026**. Final scientific documentation and final review/packaging are planned for January 2027. These future dates are planning windows and should be updated when confirmed.

## Repository structure

| Path | Purpose |
|---|---|
| `data/` | Selected field-image samples and annotation exports; full course dataset access is documented separately. |
| `documentation/` | Lab guide, task log, requirements, scenario models, UPPAAL models, and project planning. |
| `experiments/` | Annotation-tool exports and visual comparison/evaluation artefacts. |
| `notebooks/` | Data analysis and segmentation experiments. |
| `Final_Model/` | Final U-Net model configuration, inference notebook, weights, and evaluation-related files. |
| `utils/` | Reusable dataset and annotation utilities. |

## Key project documents

- [Three-scenario modelling guide](documentation/ADAS_Lab02_Updated_Scenario_Guide.md)
- [Task log](documentation/TASK_LOG.md)
- [Project Gantt chart](documentation/project_management/GANTT.md)
- [Milestone schedule](documentation/project_management/milestones.csv)
- [System modelling index](documentation/system_modelling/README.md)
- [Contribution guide](contribution.md)

## Contributors

The project is a collaborative effort by **Sadim Rahman Badhan**, **Md Arman Zaid Efty**, and **Oyemade Oluwasholape Daniel**. Their recorded work packages and completion dates are maintained in the task log. Thank you to all contributors for the systems modelling, dataset preparation, annotation, and model-development work.

## Data and reproducibility

The repository contains selected samples and project artefacts rather than necessarily the complete course dataset. See [data/README.md](data/README.md) for the course data location and access notes. Follow the relevant directory README files before running utilities or notebooks.

For contribution workflow and branch/PR conventions, see [contribution.md](contribution.md).
