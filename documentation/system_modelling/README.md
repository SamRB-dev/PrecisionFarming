# System modelling

We organize the system requirements, scenario models, and timed automata verification artefacts here.

## Directory contents

| Path | Contents |
|---|---|
| `Requirements/` | System level requirements diagrams. We preserve requirement IDs across scenario models. |
| `scenario_01_field_survey_and_weed_detection/` | Field survey and weed detection models. |
| `scenario_02_task_coordination_and_weed_removal/` | Tractor task coordination and treatment models. |
| `scenario_03_communication_failure/` | Communication loss and recovery models. |
| `uppaal/` | Timed automata models and simulation traces. |

## Scenario artefacts

| Scenario | Directory |
|---|---|
| SC 01: Field survey and weed detection | [scenario_01_field_survey_and_weed_detection](scenario_01_field_survey_and_weed_detection/) |
| SC 02: Task coordination and weed removal | [scenario_02_task_coordination_and_weed_removal](scenario_02_task_coordination_and_weed_removal/) |
| SC 03: Communication failure | [scenario_03_communication_failure](scenario_03_communication_failure/) |

Each scenario directory should contain its activity diagram, use case diagram, and scenario specific requirement artefacts where available. We retain editable source files alongside rendered exports.

## Naming convention

We use lowercase snake case, scenario prefixes `scenario_01`, `scenario_02`, and `scenario_03`, plus descriptive artefact suffixes such as `activity_diagram`, `use_case_diagram`, and `requirements_diagram`. We keep editable files such as `.drawio` and model source files paired with rendered previews such as `.png`.
