# SC-03 — Communication failure and recovery

This scenario models how the autonomous tractor responds when communication with the Control Station is interrupted. The main objective is to keep the vehicle in a safe state until communication, task information, and operating conditions have been checked.

## Main flow

1. The tractor detects communication loss.
2. It stops movement and disables the weed-removal mechanism.
3. It attempts to reconnect within the configured timeout.
4. If the timeout expires, it enters a stopped timeout state and stores the failure.
5. After communication returns, task status and safety conditions are checked before operation can resume.

## Requirements

The scenario primarily addresses **FR-08 to FR-09** and **SR-08 to SR-11**. Refer to the [shared requirements baseline](../../ADAS_Lab02_Updated_Scenario_Guide.md).

## Model artefacts

| Artefact | File |
|---|---|
| Activity diagram preview | [scenario_03_activity_diagram.png](scenario_03_activity_diagram.png) |
| Editable activity diagram | [scenario_03_activity_diagram.json](scenario_03_activity_diagram.json) |
| Use-case diagram preview | [scenario_03_use_case_diagram.png](scenario_03_use_case_diagram.png) |
| Use-case source | [scenario_03_use_case_diagram.json](scenario_03_use_case_diagram.json) |
| UPPAAL model | [scenario_03_communication_recovery.xml](../uppaal/scenario_03_communication_recovery.xml) |

## Verification note

The standalone model contains saved successful results for stopped-state safety, timeout reachability, and recovery checks. See the [UPPAAL overview](../uppaal/README.md). The model verifies abstract timed behaviour; it does not measure real communication coverage or physical stopping performance.
