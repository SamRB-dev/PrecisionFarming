# System modelling

This area contains the system requirements, three scenario models, and the supporting UPPAAL verification and validation records.

## System requirements

The shared functional and safety requirements are maintained in the [three-scenario guide](../ADAS_Lab02_Updated_Scenario_Guide.md). Editable requirement diagrams and their previews are in [Requirements/](Requirements/).

## Scenarios

| Scenario | Focus | Documentation and models |
|---|---|---|
| [SC-01](scenario_01_field_survey_and_weed_detection/README.md) | Drone field survey and weed detection | [Scenario folder](scenario_01_field_survey_and_weed_detection/) |
| [SC-02](scenario_02_task_coordination_and_weed_removal/README.md) | Task coordination and tractor weed removal | [Scenario folder](scenario_02_task_coordination_and_weed_removal/) |
| [SC-03](scenario_03_communication_failure/README.md) | Communication failure and safe recovery | [Scenario folder](scenario_03_communication_failure/) |

Each scenario README provides a short overview and links to the available diagrams and UPPAAL model. Editable diagram sources are retained alongside rendered previews where available.

## Verification and validation

- [UPPAAL models and saved verification queries](uppaal/README.md)
- [Use-case completeness review](validation/Use_Case_Completeness_Validation_Final.md)
- [Cross-scenario integration review and traceability](validation/Cross_Scenario_Integration_Review_and_Traceability.md)

A diagram or model describes intended behaviour; a verification claim should always be supported by the corresponding query and result. The current cross-scenario review distinguishes the standalone models from a combined integrated model.
