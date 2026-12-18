# UPPAAL models

The three UPPAAL models represent the scenarios separately. Their saved query results are embedded in the XML files.

## Models and recorded evidence

| Scenario | Model | Recorded query results |
|---|---|---|
| SC-01 — Field survey and weed detection | [scenario_01.xml](scenario_01.xml) | 4 successful, 1 failed |
| SC-02 — Task coordination and weed removal | [scenario_02.xml](scenario_02.xml) | 11 successful |
| SC-03 — Communication failure and recovery | [scenario_03_communication_recovery.xml](scenario_03_communication_recovery.xml) | 15 successful |

These counts describe the saved results in the current XML files; they are not a claim that the queries were rerun during this documentation update.

## What the models demonstrate

- **SC-01:** field validation before surveying, weed geolocation conditions, and reachability of survey completion. The universal query `A<> Process.end_survey` is saved as failed, while `E<> Process.end_survey` succeeds. Completion is therefore possible, but not guaranteed on every path.
- **SC-02:** deadlock freedom, stationary tool operation, target verification, task outcome reporting, and obstacle stopping/recovery.
- **SC-03:** stopped behaviour during communication loss, timeout reachability, failure storage, and recovery checks before returning to operation.

## Verification guidance

When updating a model, record the exact query, result, and relevant assumptions. Distinguish between:

- **Safety:** an unsafe state is never reachable.
- **Reachability:** at least one execution can reach a state.
- **Liveness:** a desired outcome eventually occurs under the model's assumptions.

A successful reachability query does not prove that every execution completes. UPPAAL results also apply to the model's abstractions; they do not establish physical performance such as real radio coverage, sensor accuracy, or stopping distance.

The [cross-scenario review](../validation/Cross_Scenario_Integration_Review_and_Traceability.md) documents the expected interfaces and the remaining integration questions. Do not interpret the three standalone XML models as one combined verified model.

A simulation trace is retained at [scenario_01_ideal_simulation.xtr](scenario_01_ideal_simulation.xtr).
