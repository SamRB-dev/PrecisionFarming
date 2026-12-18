# Project management

The project schedule separates recorded completion evidence from forward-looking milestones.

## Schedule files

| File | Purpose |
|---|---|
| [GANTT.md](GANTT.md) | Generated schedule table and visual timeline. |
| [milestones.csv](milestones.csv) | Source data for planned milestones. |
| [generate_gantt.py](generate_gantt.py) | Regenerates the Gantt from the task log and milestone data. |

Completed work is read from [TASK_LOG.md](../TASK_LOG.md). Planned milestones remain separate until their completion is recorded. Update the source files, then run:

```bash
python documentation/project_management/generate_gantt.py
```

Do not edit the generated Gantt by hand; regenerate it after changing its sources.
