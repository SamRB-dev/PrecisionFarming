![Precision Farming: Autonomous Farming System](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=30&pause=900&color=2F855A&center=true&vCenter=true&width=1000&lines=Precision+Farming%3A+Autonomous+Farming+System)

We are building an autonomous farming system that combines aerial field inspection, deep-learning-based weed detection, coordinated task planning, and autonomous ground-vehicle operation.

A drone surveys the field and identifies suspected weeds. The control station uses these observations to coordinate treatment tasks, while an autonomous tractor performs weed removal with safety and communication recovery in mind.

## Project status

The next milestone is competition demonstration preparation and rehearsal on **19 December 2026**. Final scientific documentation and review packaging are planned for **January 2027**; exact completion and submission dates are not confirmed.

See the [project timeline](documentation/project_management/GANTT.md) for completed work and planned milestones.

## Current U-Net evaluation

The current Dataset V2 test results are recorded in [final test metrics](Final_Model/result/metrics/final_test_results.csv). The best reported configuration in that file is **TTA + 0.40**.

| Metric | Test result |
|---|---:|
| Overall pixel accuracy | **97.41%** |
| Crop IoU | **85.41%** |
| Weed IoU | **44.33%** |
| Mean IoU | **64.87%** |
| Weed precision | **62.76%** |
| Weed recall | **60.15%** |
| Weed Dice score | **61.43%** |

Pixel accuracy is influenced by the large background and crop regions, so weed-specific metrics are important when assessing segmentation quality. Test-time augmentation (TTA) slightly improves the reported metrics over the original configuration, at the cost of higher inference latency. See the [inference speed results](Final_Model/result/metrics/inference_speed_results.csv).

The [Final_Model directory](Final_Model/) contains the model weights, configuration, inference notebooks, dataset split, and evaluation artefacts.

## Repository structure

| Directory | Contents |
|---|---|
| [`.github/`](.github/) | GitHub Actions and repository automation. |
| [`Final_Model/`](Final_Model/) | Final U-Net model, inference notebooks, weights, and results. |
| [`data/`](data/) | Selected field images, dataset samples, and annotation exports. |
| [`documentation/`](documentation/) | Project guides, system models, verification records, and planning. |
| [`experiments/`](experiments/) | Annotation comparisons and model experiments. |
| [`notebooks/`](notebooks/) | Dataset analysis, annotation, training, and evaluation notebooks. |
| [`utils/`](utils/) | Dataset, annotation, and evaluation utilities. |

## Key documentation

| Document | What it covers |
|---|---|
| [Documentation index](documentation/README.md) | Main project documentation and entry points. |
| [Three-scenario guide](documentation/ADAS_Lab02_Updated_Scenario_Guide.md) | System requirements, scenario definitions, and modelling guidance. |
| [System modelling](documentation/system_modelling/README.md) | Requirements, scenario diagrams, and UPPAAL models. |
| [UPPAAL verification](documentation/system_modelling/uppaal/README.md) | Models, saved queries, and verification notes. |
| [Task log](documentation/TASK_LOG.md) | Recorded work and upcoming milestones. |
| [Project Gantt](documentation/project_management/GANTT.md) | Detailed schedule and timeline. |
| [Contribution guide](contribution.md) | Branch, commit, and pull request workflow. |

## Contributors

| Author | GitHub |
|---|---|
| Sadim Rahman Badhan | [@SamRB-dev](https://github.com/SamRB-dev) |
| Md Arman Zaid Efty | [@Azefty](https://github.com/Azefty) |
| Oyemade Oluwasholape Daniel | [@Oluwasholape](https://github.com/Oluwasholape) |

We keep selected samples and project artefacts in this repository. The complete course dataset may be hosted separately. See [data/README.md](data/README.md) for access information.
