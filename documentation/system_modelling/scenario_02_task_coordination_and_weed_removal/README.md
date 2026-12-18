# SC-02 — Task coordination and weed removal

The Control Station coordinates weed-removal tasks and an autonomous tractor executes them. The scenario covers task assignment, navigation, target verification, weed removal, and reporting the task outcome.

## Main flow

1. The Control Station creates and assigns a removal task.
2. The tractor receives the task and navigates toward the target.
3. The tractor checks the target before treatment.
4. The configured removal mechanism operates while the tractor is stationary.
5. The tractor reports the task outcome to the Control Station.

The UPPAAL model also represents obstacle detection, stopping, and resuming navigation when the path clears.

## Requirements

The scenario primarily addresses **FR-04 to FR-07** and **SR-01 to SR-07**. Refer to the [shared requirements baseline](../../ADAS_Lab02_Updated_Scenario_Guide.md).

## Model artefacts

| Artefact | File |
|---|---|
| Activity diagram preview | [scenario_02_activity_diagram.png](scenario_02_activity_diagram.png) |
| Editable activity diagram | [scenario_02_activity_diagram.drawio](scenario_02_activity_diagram.drawio) |
| Use-case diagram preview | [scenario_02_use_case_diagram.png](scenario_02_use_case_diagram.png) |
| Editable use-case diagram | [scenario_02_use_case_diagram.drawio](scenario_02_use_case_diagram.drawio) |
| Requirements diagram preview | [scenario_02_requirements_diagram.png](scenario_02_requirements_diagram.png) |
| Editable requirements diagram | [scenario_02_requirements_diagram.drawio](scenario_02_requirements_diagram.drawio) |
| UPPAAL model | [scenario_02.xml](../uppaal/scenario_02.xml) |

## Verification note

The standalone model contains saved successful results for its recorded safety, obstacle-handling, and reachability queries. See the [UPPAAL overview](../uppaal/README.md) for the scope and interpretation of those results.
