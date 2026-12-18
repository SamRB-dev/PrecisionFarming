#!/usr/bin/env python3
"""Generate the single-chart project timeline from maintained source records."""

import csv
import re
from datetime import datetime
from pathlib import Path

# This is what's happening: define source paths and stable task identifiers.
ROOT = Path(__file__).resolve().parents[2]  # Resolve the repository root.
TASK_LOG = ROOT / "documentation" / "TASK_LOG.md"  # Locate completed-work records.
MILESTONES = ROOT / "documentation" / "project_management" / "milestones.csv"  # Locate planned milestones.
OUTPUT = ROOT / "documentation" / "project_management" / "GANTT.md"  # Locate generated output.
DATE_FORMATS = ("%d %b %Y", "%d %B %Y", "%Y-%m-%d")  # Support source date formats.
TASK_IDS = {"Task 1": ("T1-A", "T1-B", "T1-C1", "T1-C2", "T1-C3", "T1-D"), "Task 2: Scenario based task": ("SC-01", "SC-02", "SC-03"), "Task 3: Auto labelling and segmentation": ("T3-A", "T3-B", "T3-C", "T3-D", "T3-E", "T3-F")}  # Map task-log rows to stable references.
PHASE_LABELS = {"Task 1": "Task 1", "Task 2: Scenario based task": "Task 2", "Task 3: Auto labelling and segmentation": "Task 3"}  # Keep Mermaid section labels short to avoid overlap.

# This is what's happening: normalize source dates to ISO format.
def parse_date(value: str) -> str:
    """Return an ISO date for a supported source format."""
    if not isinstance(value, str):  # Validate input type.
        raise TypeError("Date values must be strings.")  # Fail specifically.
    for date_format in DATE_FORMATS:  # Try each supported format.
        try:
            return datetime.strptime(value.strip(), date_format).date().isoformat()  # Normalize valid date.
        except ValueError:  # Handle only date parsing failures.
            continue  # Try the next format.
    return ""  # Leave unsupported dates explicit.

# This is what's happening: sanitize Mermaid labels while preserving task wording.
def clean_label(value: str) -> str:
    """Replace Mermaid-sensitive separators and normalize whitespace."""
    if not isinstance(value, str) or not value.strip():  # Validate label.
        raise ValueError("Chart labels must be non-empty strings.")  # Fail clearly.
    return re.sub(r"\\s+", " ", re.sub(r"[:|]", " ", value)).strip()  # Sanitize chart syntax.

# This is what's happening: parse task records and retain every source field.
def read_tasks() -> list[dict[str, str]]:
    """Read completed tasks from the task-log Markdown tables."""
    records: list[dict[str, str]] = []  # Store parsed records.
    section = ""  # Track the current task-log section.
    with TASK_LOG.open("r", encoding="utf-8") as source_file:  # Open source safely.
        for line in source_file:  # Process source lines in order.
            if line.startswith("## Task "):  # Detect a new work package.
                section = line.lstrip("# ").strip()  # Store its heading.
            if not line.strip().startswith("|"):  # Ignore non-table lines.
                continue  # Continue parsing.
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split Markdown cells.
            if cells and cells[0] == "Name":  # Skip table headers.
                continue  # Continue parsing.
            if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in cells):  # Skip table separators.
                continue  # Continue parsing.
            if len(cells) < 4:  # Validate source schema.
                raise ValueError(f"Incomplete task-log row: {line.strip()}")  # Identify malformed row.
            owner, task, raw_date, deadline = cells[:4]  # Extract exact source fields.
            completed = parse_date(raw_date)  # Normalize completion date.
            if not all((owner, task, completed, deadline)):  # Validate required values.
                raise ValueError(f"Missing task field: {line.strip()}")  # Fail loudly.
            if section not in TASK_IDS:  # Validate phase mapping.
                raise ValueError(f"No task ID mapping for phase: {section}")  # Prevent silent omission.
            records.append({"phase": section, "owner": owner, "task": task, "date": completed, "deadline": deadline})  # Preserve source wording.
    for phase, identifiers in TASK_IDS.items():  # Validate task-ID mapping.
        count = sum(record["phase"] == phase for record in records)  # Count phase records.
        if count != len(identifiers):  # Detect source changes.
            raise ValueError(f"{phase}: expected {len(identifiers)} rows, found {count}.")  # Require explicit mapping updates.
    return records  # Return completed tasks.

# This is what's happening: validate and load planned milestone records.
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
            notes = (row.get("Notes") or "").strip()  # Preserve planning notes.
            if not task or not start or not end or status not in {"planned", "done", "official"}:  # Validate fields.
                raise ValueError(f"Invalid milestone record: {row}")  # Identify invalid row.
            if end < start:  # Validate date order.
                raise ValueError(f"Milestone end precedes start: {task}")  # Identify invalid range.
            records.append({"task": task, "start": start, "end": end, "status": status, "notes": notes})  # Preserve milestone data.
    return records  # Return planned milestones.

# This is what's happening: render one continuous chart with short phase headings and full task labels.
def render(tasks: list[dict[str, str]], milestones: list[dict[str, str]]) -> str:
    """Render a single Mermaid chart and the complete source traceability registers."""
    counts: dict[str, int] = {}  # Track task position within each phase.
    lines = ["# Autonomous Systems B — Project Gantt", "", "> One continuous timeline, grouped by the three work packages recorded in TASK_LOG.md. Phase headings are deliberately short; task labels retain the source task wording.", "", "## At a glance", "", f"- **{len(tasks)} completed task records** across three work packages.", f"- **{len(milestones)} planned milestones** shown after the completed work.", "- Completed tasks are date markers because TASK_LOG.md records completion dates, not start dates or durations.", "", "## Project timeline", "", "```mermaid", "gantt", "    title Autonomous Systems B — project timeline", "    dateFormat YYYY-MM-DD", "    axisFormat %d %b", "    tickInterval 1week", "    todayMarker off", ""]  # Start the single timeline.
    for task in tasks:  # Render each task in source order.
        phase = task["phase"]  # Read its source work package.
        counts[phase] = counts.get(phase, 0) + 1  # Increment phase row number.
        identifier = TASK_IDS[phase][counts[phase] - 1]  # Resolve stable task reference.
        if counts[phase] == 1:  # Add the work-package heading once.
            lines.append(f"    section {PHASE_LABELS[phase]}")  # Keep heading text compact.
        label = clean_label(f"{identifier} — {task['task']}")  # Keep the task-log wording visible.
        lines.append(f"    {label} :milestone, {task['date']}, 0d")  # Show the actual completion date only.
    lines.append("    section Planned milestones")  # Separate planned targets in the same chart.
    for item in milestones:  # Render each planned milestone.
        label = clean_label(item["task"])  # Preserve its source CSV title.
        if item["start"] == item["end"]:  # Handle a single-date target.
            lines.append(f"    {label} :milestone, {item['start']}, 0d")  # Render milestone marker.
        else:  # Handle a multi-day planning window.
            lines.append(f"    {label} :{item['start']}, {item['end']}")  # Preserve date range.
    lines.extend(["```", "", "## Detailed task register", "", "| ID | Work package | Task (as recorded) | Owner | Date completed | Deadline | Status |", "|---|---|---|---|---|---|---|"])  # Start the full task register.
    counts.clear()  # Reset task positions.
    for task in tasks:  # Add each original task record.
        phase = task["phase"]  # Read its phase.
        counts[phase] = counts.get(phase, 0) + 1  # Increment phase row.
        identifier = TASK_IDS[phase][counts[phase] - 1]  # Resolve stable ID.
        description = task["task"].replace("|", "\\|")  # Escape Markdown table separators.
        lines.append(f"| {identifier} | {PHASE_LABELS[phase]} | {description} | {task['owner']} | {task['date']} | {task['deadline']} | Completed |")  # Preserve source traceability.
    lines.extend(["", "## Planned milestone register", "", "| Milestone | Target window | Status | Notes |", "|---|---|---|---|"])  # Start milestone register.
    for item in milestones:  # Add all milestone details.
        window = item["start"] if item["start"] == item["end"] else f"{item['start']} → {item['end']}"  # Format target window.
        notes = item["notes"].replace("|", "\\|")  # Escape Markdown separators.
        lines.append(f"| {item['task']} | {window} | {item['status']} | {notes} |")  # Preserve source notes.
    lines.extend(["", "## How to read this timeline", "", "- **Task 1, Task 2, and Task 3** are the work-package headings from the task log; each task appears beneath its corresponding heading.", "- **Task labels** retain the task-log descriptions. The IDs are added only as cross-references to the detailed register.", "- **Completed markers** indicate recorded completion dates only; they do not imply task duration or dependency order.", "- **Planned milestones** remain planned until the source milestone CSV is updated.", "- **Source of truth:** update the task log or milestone CSV, then run `python documentation/project_management/generate_gantt.py`.", ""])  # Add interpretation and maintenance notes.
    return "\n".join(lines)  # Return generated Markdown.

# This is what's happening: generate GANTT.md from the maintained source files.
def main() -> None:
    """Generate the project Gantt document."""
    document = render(read_tasks(), read_milestones())  # Load, validate, and render source records.
    with OUTPUT.open("w", encoding="utf-8") as output_file:  # Open output safely.
        output_file.write(document)  # Write generated Markdown.

if __name__ == "__main__":  # Run only when executed directly.
    main()  # Regenerate GANTT.md.
