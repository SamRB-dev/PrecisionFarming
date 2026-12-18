# SC-01 — Field survey and weed detection

The drone surveys an assigned agricultural field, captures observations, identifies suspected weeds, and records their geographic locations. The scenario focuses on the perception and field-observation stage of the wider weed-management workflow.

## Main flow

1. The operator selects a field for inspection.
2. The system validates the field information.
3. The drone surveys the field and captures images.
4. The perception process classifies plants and identifies suspected weeds.
5. Weed locations are stored and made available for reporting.

## Requirements

The scenario primarily addresses **FR-01 to FR-03**. Refer to the [shared requirements baseline](../../ADAS_Lab02_Updated_Scenario_Guide.md) for the authoritative requirement descriptions.

## Model artefacts

| Artefact | File |
|---|---|
| Activity diagram preview | [scenario_01_activity_diagram.png](scenario_01_activity_diagram.png) |
| Editable activity diagram | [scenario_01_activity_diagram.json](scenario_01_activity_diagram.json) |
| Use-case diagram preview | [scenario_01_use_case_diagram.png](scenario_01_use_case_diagram.png) |
| Use-case source | [scenario_01use_case.json](scenario_01use_case.json) |
| UPPAAL model | [scenario_01.xml](../uppaal/scenario_01.xml) |

## Verification note

The saved UPPAAL queries are listed in the [UPPAAL overview](../uppaal/README.md). In particular, the model contains both a successful existential completion query and a failed universal completion query. This distinction matters: the model demonstrates that survey completion is reachable, but does not establish that every possible execution completes.
