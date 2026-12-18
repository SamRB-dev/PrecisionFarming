#!/usr/bin/env python3
"""Generate the detailed project timeline from maintained source records."""

import csv
import re
from datetime import datetime
from pathlib import Path

# This is what's happening: define source paths and stable chart identifiers.
ROOT = Path(__file__).resolve().parents[2]  # Resolve the repository root.
TASK_LOG = ROOT / "documentation" / "TASK_LOG.md"  # Locate completed-work records.
MILESTONES = ROOT / "documentation" / "project_management" / "milestones.csv"  # Locate planned milestones.
OUTPUT = ROOT / "documentation" / "project_management" / "GANTT.md"  # Locate generated output.
DATE_FORMATS = ("%d %b %Y", "%d %B %Y", "%Y-%m-%d")  # Support source date formats.
IDS = {"Task 1": ("T1-A", "T1-B", "T1-C1", "T1-C2", "T1-C3", "T1-D"), "Task 2: Scenario based task": ("SC-01", "SC-02", "SC-03"), "Task 3: Auto labelling and segmentation": ("T3-A", "T3-B", "T3-C", "T3-D", "T3-E", "T3-F")}  # Map rows to stable IDs.
PHASES = {"Task 1": "Task 1 — Dataset preparation", "Task 2: Scenario based task": "Task 2 — Scenario modelling", "Task 3: Auto labelling and segmentation": "Task 3 — Auto-labelling and segmentation"}  # Use short section headings to reduce chart collisions.
MILESTONE_IDS = {"Automated labelling and learning pipeline": "M1 — Auto-labelling pipeline", "Integrated coordinated autonomous vehicles and DL": "M2 — Vehicle and DL integration", "Competition demo preparation and rehearsal": "M3 — Competition rehearsal", "Final scientific documentation": "M4 — Final documentation", "Final review packaging submission": "M5 — Final submission"}  # Use short chart labels while retaining full names in the table.
LABELS = {"T1-A": "Sampling, observations and manifest", "T1-B": "Classes, annotations and tool comparison", "T1-C1": "annot_list_1 comparison script, images and samples", "T1-C2": "annot_list_2 comparison table and samples", "T1-C3": "Individual annotation samples", "T1-D": "Dataset validation and documentation", "SC-01": "Field survey and weed detection", "SC-02": "Task coordination and weed removal", "SC-03": "Communication failure", "T3-A": "Dataset preparation and baseline training", "T3-B": "Cross-scenario review and traceability", "T3-C": "U-Net training and evaluation", "T3-D": "Additional image annotation and inspection", "T3-E": "Dataset-v2 compilation", "T3-F": "Model update, fine-tuning and inference tests"}  # Keep chart labels concise.

# This is what's happening: normalize source dates or return an empty value.
def parse_date(value: str) -> str:
    """Return an ISO date for a supported source format."""
    if not isinstance(value, str):  # Validate input type.
        raise TypeError("Date values must be strings.")  # Fail specifically.
    for date_format in DATE_FORMATS:  # Try supported formats.
        try:
            return datetime.strptime(value.strip(), date_format).date().isoformat()  # Normalize date.
        except ValueError:  # Handle date parsing failures only.
            continue  # Try the next format.
    return ""  # Leave unsupported dates explicit.

# This is what's happening: sanitize Mermaid labels.
def clean_label(value: str) -> str:
    """Remove Mermaid-sensitive separators and normalize whitespace."""
    if not isinstance(value, str) or not value.strip():  # Validate label.
        raise ValueError("Chart labels must be non-empty strings.")  # Fail clearly.
    return re.sub(r"\\s+", " ", re.sub(r"[:|]", " ", value)).strip()  # Sanitize label.

# This is what's happening: parse task-log rows and preserve all source fields.
def read_tasks() -> list[dict[str, str]]:
    """Read completed tasks with owner, completion date, and deadline."""
    records: list[dict[str, str]] = []  # Store parsed records.
    section = ""  # Track the current phase.
    with TASK_LOG.open("r", encoding="utf-8") as source_file:  # Open source safely.
        for line in source_file:  # Process source lines.
            if line.startswith("## Task "):  # Detect a new phase.
                section = line.lstrip("# ").strip()  # Store phase heading.
            if not line.strip().startswith("|"):  # Ignore non-table lines.
                continue  # Continue parsing.
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split Markdown cells.
            if cells and cells[0] == "Name":  # Skip table headers.
                continue  # Continue parsing.
            if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in cells):  # Skip table separators.
                continue  # Continue parsing.
            if len(cells) < 4:  # Validate source row.
                raise ValueError(f"Incomplete task-log row: {line.strip()}")  # Report malformed row.
            owner, task, raw_date, deadline = cells[:4]  # Extract source columns.
            completed = parse_date(raw_date)  # Normalize completion date.
            if not all((owner, task, completed, deadline)):  # Validate required values.
                raise ValueError(f"Missing task field: {line.strip()}")  # Fail loudly.
            if section not in IDS:  # Validate phase mapping.
                raise ValueError(f"No chart ID mapping for phase: {section}")  # Prevent omissions.
            records.append({"phase": section, "owner": owner, "task": task, "date": completed, "deadline": deadline})  # Preserve source fields.
    for phase, identifiers in IDS.items():  # Validate ID counts.
        count = sum(record["phase"] == phase for record in records)  # Count phase rows.
        if count != len(identifiers):  # Detect task-log changes.
            raise ValueError(f"{phase}: expected {len(identifiers)} rows, found {count}.")  # Require mapping update.
    return records  # Return completed tasks.

# This is what's happening: validate and load the planned milestone CSV.
def read_milestones() -> list[dict[str, str]]:
    """Read milestone names, date windows, statuses, and notes."""
    required = {"Task", "Start", "End", "Status", "Notes"}  # Define required columns.
    records: list[dict[str, str]] = []  # Store validated milestones.
    with MILESTONES.open("r", encoding="utf-8", newline="") as source_file:  # Open CSV safely.
        reader = csv.DictReader(source_file)  # Read named columns.
        if not required.issubset(reader.fieldnames or []):  # Validate header.
            raise ValueError("Milestone CSV is missing required columns.")  # Report missing schema.
        for row in reader:  # Validate each milestone.
            task = (row.get("Task") or "").strip()  # Read title.
            start = parse_date(row.get("Start") or "")  # Normalize start.
            end = parse_date(row.get("End") or "")  # Normalize end.
            status = (row.get("Status") or "").strip().lower()  # Normalize status.
            notes = (row.get("Notes") or "").strip()  # Preserve notes.
            if not task or not start or not end or status not in {"planned", "done", "official"}:  # Validate fields.
                raise ValueError(f"Invalid milestone record: {row}")  # Report invalid row.
            if end < start:  # Validate chronology.
                raise ValueError(f"Milestone end precedes start: {task}")  # Report invalid range.
            records.append({"task": task, "start": start, "end": end, "status": status, "notes": notes})  # Preserve record.
    return records  # Return milestones.

# This is what's happening: render the compact timeline and detailed task register.
def render(tasks: list[dict[str, str]], milestones: list[dict[str, str]]) -> str:
    """Build the Gantt Markdown while retaining full task traceability."""
    lines = ["# Autonomous Systems B — Project Gantt", "", "> Short chart labels map to the full task register below. Task descriptions, owners, completion dates, and deadlines are retained from the source log.", "", "## At a glance", "", f"- **{len(tasks)} completed task records** across three work packages.", f"- **{len(milestones)} planned milestones** shown separately from completed work.", "- Completed tasks are date markers because the task log records completion dates, not start dates or durations.", "", "## Timeline", "", "```mermaid", "gantt", "    title Autonomous Systems B — project timeline", "    dateFormat YYYY-MM-DD", "    axisFormat %d %b", "    tickInterval 1week", "    todayMarker off", ""]
    counts: dict[str, int] = {}  # Track row positions within each phase.
    for task in tasks:  # Render completed tasks in source order.
        phase = task["phase"]  # Read phase.
        counts[phase] = counts.get(phase, 0) + 1  # Increment row position.
        identifier = IDS[phase][counts[phase] - 1]  # Resolve task ID.
        if counts[phase] == 1:  # Add phase heading once.
            lines.append(f"    section {PHASES[phase]}")  # Render phase.
        label = clean_label(identifier)  # Keep chart labels to stable IDs only.
        lines.append(f"    {label} :milestone, {task['date']}, 0d")  # Mark completion date only.
    lines.append("    section Planned milestones")  # Separate future targets.
    for item in milestones:  # Render planned milestones.
        label = clean_label(MILESTONE_IDS.get(item["task"], item["task"]))  # Use a compact label when mapped.
        if item["start"] == item["end"]:  # Handle single-date target.
            lines.append(f"    {label} :milestone, {item['start']}, 0d")  # Render milestone marker.
        else:  # Handle a date window.
            lines.append(f"    {label} :{item['start']}, {item['end']}")  # Preserve planning range.
    lines.extend(["```", "", "## Detailed task register", "", "| ID | Work package | Task (as recorded) | Owner | Date completed | Deadline | Status |", "|---|---|---|---|---|---|---|"])
    counts.clear()  # Reset row positions for register.
    for task in tasks:  # Add every source record.
        phase = task["phase"]  # Read phase.
        counts[phase] = counts.get(phase, 0) + 1  # Increment row position.
        identifier = IDS[phase][counts[phase] - 1]  # Resolve ID.
        description = task["task"].replace("|", "\\|")  # Escape Markdown table separators.
        lines.append(f"| {identifier} | {PHASES[phase]} | {description} | {task['owner']} | {task['date']} | {task['deadline']} | Completed |")  # Preserve details.
    lines.extend(["", "## Planned milestones", "", "| Milestone | Target window | Status | Notes |", "|---|---|---|---|"])
    for item in milestones:  # Add every planned target.
        window = item["start"] if item["start"] == item["end"] else f"{item['start']} → {item['end']}"  # Format window.
        notes = item["notes"].replace("|", "\\|")  # Escape Markdown separators.
        lines.append(f"| {item['task']} | {window} | {item['status']} | {notes} |")  # Preserve milestone details.
    lines.extend(["", "## How to read this timeline", "", "- **Task IDs** are used as chart labels to avoid collisions; full task descriptions and milestone names are retained in the tables below.", "- **Completed markers** indicate recorded completion dates only; they do not imply task duration or dependency order.", "- **Owners and deadlines** are retained from the task log. Relative deadlines such as “Before Christmas” remain unchanged.", "- **Planned milestones** come from the milestone CSV and remain planned until the source record is updated.", "- **Source of truth:** update the task log or milestone CSV, then run python documentation/project_management/generate_gantt.py.", ""])
    return "\n".join(lines)  # Return complete Markdown.

# This is what's happening: generate GANTT.md from the maintained source files.
def main() -> None:
    """Generate the project Gantt document."""
    document = render(read_tasks(), read_milestones())  # Load, validate, and render.
    with OUTPUT.open("w", encoding="utf-8") as output_file:  # Open output safely.
        output_file.write(document)  # Write generated document.

if __name__ == "__main__":  # Run only when invoked directly.
    main()  # Regenerate GANTT.md.
