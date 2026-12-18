#!/usr/bin/env python3
"""Generate the single-chart project timeline from maintained source records."""

import csv
import re
from datetime import datetime
from pathlib import Path

# This is what's happening: define source paths and stable task identifiers.
ROOT = Path(__file__).resolve().parents[2]  # Resolve the repository root.
TASK_LOG = ROOT / "documentation" / "TASK_LOG.md"  # Locate completed-work records.
MILESTONES = ROOT / "documentation" / "project_management" / "milestones.csv"  # Locate milestone records.
OUTPUT = ROOT / "documentation" / "project_management" / "GANTT.md"  # Locate generated output.
DATE_FORMATS = ("%d %b %Y", "%d %B %Y", "%Y-%m-%d")  # Support source date formats.
TASK_IDS = {"Task 1": ("T1-A", "T1-B", "T1-C1", "T1-C2", "T1-C3", "T1-D"), "Task 2: Scenario based task": ("SC-01", "SC-02", "SC-03"), "Task 3: Auto labelling and segmentation": ("T3-A", "T3-B", "T3-C", "T3-D", "T3-E", "T3-F")}  # Map task-log rows to IDs.
PHASE_LABELS = {"Task 1": "Task 1", "Task 2: Scenario based task": "Task 2", "Task 3: Auto labelling and segmentation": "Task 3"}  # Keep chart section headings short.
CHART_LABELS = {"T1-A": "Sampling, observations and manifest", "T1-B": "Classes, annotations and tool comparison", "T1-C1": "annot_list_1 comparison and samples", "T1-C2": "annot_list_2 comparison and samples", "T1-C3": "Individual annotation samples", "T1-D": "Dataset validation and documentation", "SC-01": "Field survey and weed detection", "SC-02": "Task coordination and weed removal", "SC-03": "Communication failure", "T3-A": "Dataset preparation and baseline training", "T3-B": "Cross-scenario review and traceability", "T3-C": "U-Net training and evaluation", "T3-D": "Additional image annotation", "T3-E": "Dataset-v2 compilation", "T3-F": "Model update and inference testing"}  # Keep chart labels short and readable.
MILESTONE_LABELS = {"Competition demonstration and rehearsal": "Competition demo completed", "Agile team review": "Agile team review completed", "Automated labelling and learning pipeline": "Automated labelling pipeline", "Integrated coordinated autonomous vehicles and DL": "Vehicle and DL integration", "Final scientific documentation": "Final scientific documentation", "Final review and packaging submission": "Final review and packaging submission"}  # Keep milestone labels concise.

# This is what's happening: normalize source dates to ISO format.
def parse_date(value: str) -> str:
    """Return an ISO date for a supported source format."""
    if not isinstance(value, str):  # Validate input type.
        raise TypeError("Date values must be strings.")  # Fail specifically.
    for date_format in DATE_FORMATS:  # Try each supported format.
        try:
            return datetime.strptime(value.strip(), date_format).date().isoformat()  # Normalize valid date.
        except ValueError:  # Handle date parsing failures only.
            continue  # Try the next format.
    return ""  # Leave unsupported dates explicit.

# This is what's happening: sanitize Mermaid labels and normalize whitespace.
def clean_label(value: str) -> str:
    """Replace Mermaid-sensitive separators and normalize whitespace."""
    if not isinstance(value, str) or not value.strip():  # Validate the label.
        raise ValueError("Chart labels must be non-empty strings.")  # Fail clearly.
    return re.sub(r"\s+", " ", re.sub(r"[:|]", " ", value)).strip()  # Sanitize chart syntax.

# This is what's happening: parse task records and retain every source field.
def read_tasks() -> list[dict[str, str]]:
    """Read completed tasks from the task-log Markdown tables."""
    records: list[dict[str, str]] = []  # Store parsed task records.
    section = ""  # Track the current task-log section.
    with TASK_LOG.open("r", encoding="utf-8") as source_file:  # Open source safely.
        for line in source_file:  # Process source lines in order.
            if line.startswith("## Task "):  # Detect a new work package.
                section = line.lstrip("# ").strip()  # Store its heading.
                continue  # Skip the heading itself.
            if line.startswith("## "):  # Detect non-task sections such as milestones.
                section = ""  # Stop treating following tables as task records.
                continue  # Skip the section heading.
            if section not in TASK_IDS or not line.strip().startswith("|"):  # Ignore non-task tables and prose.
                continue  # Continue parsing only task tables.
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split Markdown cells.
            if cells and cells[0] == "Name":  # Skip table headers.
                continue  # Continue parsing.
            if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in cells):  # Skip table separators.
                continue  # Continue parsing.
            if len(cells) < 4:  # Validate source schema.
                raise ValueError(f"Incomplete task-log row: {line.strip()}")  # Identify malformed row.
            owner, task, raw_date, deadline = cells[:4]  # Extract source columns.
            completed = parse_date(raw_date)  # Normalize completion date.
            if not all((owner, task, completed, deadline)):  # Validate required values.
                raise ValueError(f"Missing task field: {line.strip()}")  # Fail loudly.
            if section not in TASK_IDS:  # Validate phase mapping.
                raise ValueError(f"No task ID mapping for phase: {section}")  # Prevent silent omission.
            records.append({"phase": section, "owner": owner, "task": task, "date": completed, "deadline": deadline})  # Preserve source fields.
    for phase, identifiers in TASK_IDS.items():  # Validate stable ID mapping.
        count = sum(record["phase"] == phase for record in records)  # Count phase records.
        if count != len(identifiers):  # Detect unexpected task-log changes.
            raise ValueError(f"{phase}: expected {len(identifiers)} rows, found {count}.")  # Require explicit mapping updates.
    return records  # Return completed tasks.

# This is what's happening: validate and load completed and planned milestones.
def read_milestones() -> list[dict[str, str]]:
    """Read milestone names, date windows, statuses, and notes."""
    required = {"Task", "Start", "End", "Status", "Notes"}  # Define required CSV columns.
    records: list[dict[str, str]] = []  # Store milestone records.
    with MILESTONES.open("r", encoding="utf-8", newline="") as source_file:  # Open CSV safely.
        reader = csv.DictReader(source_file)  # Read named CSV fields.
        if not required.issubset(reader.fieldnames or []):  # Validate CSV schema.
            raise ValueError("Milestone CSV is missing required columns.")  # Report missing schema.
        for row in reader:  # Validate each milestone.
            task = (row.get("Task") or "").strip()  # Read milestone name.
            start = parse_date(row.get("Start") or "")  # Normalize start date.
            end = parse_date(row.get("End") or "")  # Normalize end date.
            status = (row.get("Status") or "").strip().lower()  # Normalize status.
            notes = (row.get("Notes") or "").strip()  # Preserve notes.
            if not task or not start or not end or status not in {"planned", "done", "official"}:  # Validate required values.
                raise ValueError(f"Invalid milestone record: {row}")  # Identify invalid row.
            if end < start:  # Validate chronological order.
                raise ValueError(f"Milestone end precedes start: {task}")  # Identify invalid date range.
            records.append({"task": task, "start": start, "end": end, "status": status, "notes": notes})  # Preserve all milestone data.
    return records  # Return milestone records.

# This is what's happening: render one chart and keep full task-log detail in its register.
def render(tasks: list[dict[str, str]], milestones: list[dict[str, str]]) -> str:
    """Render one readable chart and complete source traceability registers."""
    counts: dict[str, int] = {}  # Track task position within each phase.
    lines = ["# Autonomous Systems B — Project Gantt", "", "> One continuous timeline grouped by the three work packages in TASK_LOG.md. Concise chart labels link to the full task register.", "", "## At a glance", "", f"- **{len(tasks)} completed task records** across three work packages.", f"- **{sum(item['status'] == 'done' for item in milestones)} completed milestones**.", f"- **{sum(item['status'] == 'planned' for item in milestones)} planned milestones**.", "- Completed task markers show recorded completion dates only; task durations are not inferred.", "", "## Project timeline", "", "```mermaid", "gantt", "    title Autonomous Systems B — project timeline", "    dateFormat YYYY-MM-DD", "    axisFormat %d %b", "    tickInterval 1week", "    todayMarker off", ""]  # Start the continuous timeline.
    for task in tasks:  # Render each task in source order.
        phase = task["phase"]  # Read source work package.
        counts[phase] = counts.get(phase, 0) + 1  # Increment phase row number.
        identifier = TASK_IDS[phase][counts[phase] - 1]  # Resolve stable ID.
        if counts[phase] == 1:  # Add each phase heading once.
            lines.append(f"    section {PHASE_LABELS[phase]}")  # Keep section heading compact.
        label = clean_label(f"{identifier} — {CHART_LABELS[identifier]}")  # Use concise chart label.
        lines.append(f"    {label} :milestone, {task['date']}, 0d")  # Mark recorded completion date.
    completed = [item for item in milestones if item["status"] == "done"]  # Separate completed milestones.
    planned = [item for item in milestones if item["status"] == "planned"]  # Separate planned targets.
    if completed:  # Add completed milestone section.
        lines.append("    section Completed milestones")  # Distinguish completed milestone markers.
        for item in completed:  # Render completed milestone rows.
            label = clean_label(MILESTONE_LABELS.get(item["task"], item["task"]))  # Use concise label.
            lines.append(f"    {label} :milestone, {item['end']}, 0d")  # Mark actual completion date.
    if planned:  # Add planned milestone section.
        lines.append("    section Planned milestones")  # Distinguish future targets.
        for item in planned:  # Render planned milestone rows.
            label = clean_label(MILESTONE_LABELS.get(item["task"], item["task"]))  # Use concise label.
            if item["start"] == item["end"]:  # Handle a single-date target.
                lines.append(f"    {label} :milestone, {item['start']}, 0d")  # Render milestone marker.
            else:  # Handle a multi-day planning window.
                lines.append(f"    {label} :{item['start']}, {item['end']}")  # Preserve date range.
    lines.extend(["```", "", "## Detailed task register", "", "| ID | Work package | Task (as recorded) | Owner | Date completed | Deadline | Status |", "|---|---|---|---|---|---|---|"])  # Start full task register.
    counts.clear()  # Reset task positions.
    for task in tasks:  # Add every source task.
        phase = task["phase"]  # Read source phase.
        counts[phase] = counts.get(phase, 0) + 1  # Increment phase row.
        identifier = TASK_IDS[phase][counts[phase] - 1]  # Resolve stable ID.
        description = task["task"].replace("|", "\\|")  # Escape Markdown table separators.
        lines.append(f"| {identifier} | {PHASE_LABELS[phase]} | {description} | {task['owner']} | {task['date']} | {task['deadline']} | Completed |")  # Preserve source details.
    lines.extend(["", "## Milestone register", "", "| Milestone | Start | End | Status | Notes |", "|---|---|---|---|---|"])  # Start milestone register.
    for item in milestones:  # Add all milestone records.
        notes = item["notes"].replace("|", "\\|")  # Escape Markdown table separators.
        lines.append(f"| {item['task']} | {item['start']} | {item['end']} | {item['status'].title()} | {notes} |")  # Preserve milestone status and notes.
    lines.extend(["", "## How to read this timeline", "", "- **Task 1, Task 2, and Task 3** are the work-package headings from TASK_LOG.md.", "- **Short chart labels** prevent long text from colliding; the detailed register preserves exact task descriptions, owners, completion dates, and deadlines.", "- **Completed markers** indicate recorded completion dates only; they do not imply task duration or dependency order.", "- **Milestone status** is maintained in milestones.csv and reflected in both the chart and register.", "- **Source of truth:** update TASK_LOG.md and milestones.csv, then run the project Gantt generator.", ""])  # Add interpretation and maintenance notes.
    return "\n".join(lines)  # Return generated Markdown.

# This is what's happening: generate GANTT.md from the maintained source files.
def main() -> None:
    """Generate the project Gantt document."""
    document = render(read_tasks(), read_milestones())  # Load, validate, and render source records.
    with OUTPUT.open("w", encoding="utf-8") as output_file:  # Open output safely.
        output_file.write(document)  # Write generated Markdown.

if __name__ == "__main__":  # Run only when executed directly.
    main()  # Regenerate GANTT.md.
