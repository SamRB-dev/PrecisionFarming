# Project management

We maintain the project schedule and milestone source data here.

## Directory contents

| Path | Purpose |
|---|---|
| `GANTT.md` | Detailed schedule with completed work and planned milestones. |
| `milestones.csv` | Source data for upcoming milestones. |
| `generate_gantt.py` | Regenerates the Gantt from the task log and milestone CSV. |

Completed work comes from `documentation/TASK_LOG.md`. Planned milestones remain separate from completion evidence. We exclude Git commit statistics and individual task assignments from the Gantt.
