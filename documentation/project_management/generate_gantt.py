#!/usr/bin/env python3
"""Generate the detailed project timeline from maintained source records."""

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
TASK_IDS = {"Task 1": ("T1-A", "T1-B", "T1-C1", "T1-C2", "T1-C3", "T1-D"), "Task 2: Scenario based task": ("SC-01", "SC-02", "SC-03"), "Task 3: Auto labelling and segmentation": ("T3-A", "T3-B", "T3-C", "T3-D", "T3-E", "T3-F")}  # Map task rows to stable references.
PHASE_TITLES = {"Task 1": "Task 1 — Dataset and annotation preparation", "Task 2: Scenario based task": "Task 2 — Scenario-based system modelling", "Task 3: Auto labelling and segmentation": "Task 3 — Auto-labelling and segmentation"}  # Define readable phase headings.
CHART_LABELS = {"T1-A": "Sampling, observations and manifest", "T1-B": "Classes, annotations and tool comparison", "T1-C1": "annot_list_1 comparison script, images and samples", "T1-C2": "annot_list_2 comparison table and samples", "T1-C3": "Individual annotation samples", "T1-D": "Dataset validation and documentation", "SC-01": "Field survey and weed detection using drone, UPPAAL and SysML", "SC-02": "Task coordination and weed removal", "SC-03": "Communication failure", "T3-A": "Dataset preparation, DeepLabV3+ and ResNet50 training", "T3-B": "Cross-scenario review, traceability and verification", "T3-C": "U-Net training and evaluation with ResNet", "T3-D": "Additional image annotation and inspection", "T3-E": "Dataset-v2 compilation", "T3-F": "Model update, fine-tuning, evaluation and inference testing"}  # Restore descriptive chart labels.
MILESTONE_LABELS = {"Automated labelling and learning pipeline": "Automated labelling and learning pipeline", "Integrated coordinated autonomous vehicles and DL": "Integrated coordinated autonomous vehicles and deep learning", "Competition demo preparation and rehearsal": "Competition demonstration preparation and rehearsal", "Final scientific documentation": "Final scientific documentation", "Final review packaging submission": "Final review and packaging submission"}  # Keep milestone names readable.

# This is what's happening: normalize source dates to ISO format.
def parse_date(value: str) -> str:
    """Return an ISO date for a supported source format."""
    if not isinstance(value, str):  # Validate the input type.
        raise TypeError("Date values must be strings.")  # Fail specifically.
    for date_format in DATE_FORMATS:  # Try each supported format.
        try:
            return datetime.strptime(value.strip(), date_format).date().isoformat()  # Normalize a valid date.
        except ValueError:  # Handle date parsing failures only.
            continue  # Try the next format.
    return ""  # Leave unsupported dates explicit.

# This is what's happening: sanitize text for Mermaid labels.
def clean_label(value: str) -> str:
    """Remove Mermaid-sensitive separators and normalize whitespace."""
    if not isinstance(value, str) or not value.strip():  # Validate the label.
        raise ValueError("Chart labels must be non-empty strings.")  # Fail clearly.
    return re.sub(r"\\s+", " ", re.sub(r"[:|]", " ", value)).strip()  # Sanitize the label.

# This is what's happening: parse task records while retaining source wording and ownership.
def read_tasks() -> list[dict[str, str]]:
    """Read completed tasks from the task-log Markdown tables."""
    records: list[dict[str, str]] = []  # Store parsed task records.
    section = ""  # Track the current source phase.
    with TASK_LOG.open("r", encoding="utf-8") as source_file:  # Open the source safely.
        for line in source_file:  # Process source lines in order.
            if line.startswith("## Task "):  # Detect a new phase.
                section = line.lstrip("# ").strip()  # Store the phase heading.
            if not line.strip().startswith("|"):  # Ignore non-table lines.
                continue  # Continue parsing.
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split Markdown cells.
            if cells and cells[0] == "Name":  # Skip table headers.
                continue  # Continue parsing.
            if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in cells):  # Skip table separators.
                continue  # Continue parsing.
            if len(cells) < 4:  # Validate the expected source schema.
                raise ValueError(f"Incomplete task-log row: {line.strip()}")  # Report malformed input.
            owner, task, raw_date, deadline = cells[:4]  # Extract source columns.
            completed = parse_date(raw_date)  # Normalize the completion date.
            if not all((owner, task, completed, deadline)):  # Validate required values.
                raise ValueError(f"Missing task field: {line.strip()}")  # Fail loudly.
            if section not in TASK_IDS:  # Ensure the phase has a stable mapping.
                raise ValueError(f"No task ID mapping for phase: {section}")  # Prevent silent omission.
            records.append({"phase": section, "owner": owner, "task": task, "date": completed, "deadline": deadline})  # Preserve source fields.
    for phase, identifiers in TASK_IDS.items():  # Validate task-ID mapping completeness.
        count = sum(record["phase"] == phase for record in records)  # Count phase records.
        if count != len(identifiers):  # Detect source changes.
            raise ValueError(f"{phase}: expected {len(identifiers)} rows, found {count}.")  # Require explicit mapping updates.
    return records  # Return completed task records.

# This is what's happening: validate and load planned milestones.
def read_milestones() -> list[dict[str, str]]:
    """Read milestone names, date windows, statuses, and notes."""
    required = {"Task", "Start", "End", "Status", "Notes"}  # Define required CSV columns.
    records: list[dict[str, str]] = []  # Store milestone records.
    with MILESTONES.open("r", encoding="utf-8", newline="") as source_file:  # Open CSV safely.
        reader = csv.DictReader(source_file)  # Read named CSV fields.
        if not required.issubset(reader.fieldnames or []):  # Validate the CSV header.
            raise ValueError("Milestone CSV is missing required columns.")  # Report missing schema.
        for row in reader:  # Validate each milestone row.
            task = (row.get("Task") or "").strip()  # Read the milestone name.
            start = parse_date(row.get("Start") or "")  # Normalize start date.
            end = parse_date(row.get("End") or "")  # Normalize end date.
            status = (row.get("Status") or "").strip().lower()  # Normalize status.
            notes = (row.get("Notes") or "").strip()  # Preserve planning notes.
            if not task or not start or not end or status not in {"planned", "done", "official"}:  # Validate required values.
                raise ValueError(f"Invalid milestone record: {row}")  # Identify invalid input.
            if end < start:  # Validate chronological order.
                raise ValueError(f"Milestone end precedes start: {task}")  # Identify invalid range.
            records.append({"task": task, "start": start, "end": end, "status": status, "notes": notes})  # Preserve source data.
    return records  # Return planned milestones.

# This is what's happening: render each phase as its own chart to separate headings from task rows.
def render_chart(title: str, tasks: list[dict[str, str]], phase: str) -> list[str]:
    """Render one phase chart with a dedicated row for every task."""
    lines = [f"### {title}", "", "```mermaid", "gantt", f"    title {clean_label(title)}", "    dateFormat YYYY-MM-DD", "    axisFormat %d %b", "    tickInterval 1week", "    todayMarker off", ""]  # Start an independent phase chart.
    for task in tasks:  # Render each task on its own row.
        identifier = task["id"]  # Read its stable register reference.
        label = clean_label(f"{identifier} — {CHART_LABELS[identifier]}")  # Restore descriptive labels.
        lines.append(f"    {label} :milestone, {task['date']}, 0d")  # Mark the recorded completion date only.
    lines.extend(["```", ""])  # Close the chart.
    return lines  # Return the phase section.

# This is what's happening: build the full timeline, register, and planned milestone chart.
def render(tasks: list[dict[str, str]], milestones: list[dict[str, str]]) -> str:
    """Render separate phase charts and preserve full task traceability."""
    counts: dict[str, int] = {}  # Track row positions within each phase.
    for task in tasks:  # Assign stable IDs to source task rows.
        phase = task["phase"]  # Read source phase.
        counts[phase] = counts.get(phase, 0) + 1  # Increment phase row number.
        task["id"] = TASK_IDS[phase][counts[phase] - 1]  # Attach the mapped ID.
    lines = ["# Autonomous Systems B — Project Gantt", "", "> Each work package has its own chart. The phase heading sits above its task rows, so labels are not competing with Mermaid section labels.", "", "## At a glance", "", f"- **{len(tasks)} completed task records** across three work packages.", f"- **{len(milestones)} planned milestones** shown in a separate chart.", "- Completed tasks are date markers because the task log records completion dates, not start dates or durations.", "", "## Completed work", ""]  # Add document introduction.
    for phase, title in PHASE_TITLES.items():  # Render phases in project order.
        phase_tasks = [task for task in tasks if task["phase"] == phase]  # Select this phase's records.
        lines.extend(render_chart(title, phase_tasks, phase))  # Add a separate chart for the phase.
    lines.extend(["### Planned milestones", "", "```mermaid", "gantt", "    title Planned project milestones", "    dateFormat YYYY-MM-DD", "    axisFormat %d %b", "    tickInterval 1week", "    todayMarker off", ""])  # Start the planned milestone chart.
    for item in milestones:  # Render planned milestone rows.
        label = clean_label(item["task"])  # Preserve the source milestone name.
        if item["start"] == item["end"]:  # Handle single-date milestones.
            lines.append(f"    {label} :milestone, {item['start']}, 0d")  # Render a milestone marker.
        else:  # Handle multi-day planning windows.
            lines.append(f"    {label} :{item['start']}, {item['end']}")  # Preserve the full date range.
    lines.extend(["```", "", "## Detailed task register", "", "| ID | Work package | Task (as recorded) | Owner | Date completed | Deadline | Status |", "|---|---|---|---|---|---|---|"])  # Start the complete register.
    for task in tasks:  # Add every source task.
        description = task["task"].replace("|", "\\|")  # Escape Markdown table separators.
        lines.append(f"| {task['id']} | {PHASE_TITLES[task['phase']]} | {description} | {task['owner']} | {task['date']} | {task['deadline']} | Completed |")  # Preserve all source details.
    lines.extend(["", "## Planned milestone register", "", "| Milestone | Target window | Status | Notes |", "|---|---|---|---|"])  # Start milestone details.
    for item in milestones:  # Add every planned milestone.
        window = item["start"] if item["start"] == item["end"] else f"{item['start']} → {item['end']}"  # Format the target window.
        notes = item["notes"].replace("|", "\\|")  # Escape Markdown separators.
        lines.append(f"| {item['task']} | {window} | {item['status']} | {notes} |")  # Preserve milestone notes.
    lines.extend(["", "## How to read this timeline", "", "- **Separate charts** put each phase heading above its own task rows, avoiding overlap between phase labels and task labels.", "- **Task IDs** link chart entries to the detailed register; full task descriptions, owners, completion dates, and deadlines remain available below.", "- **Completed markers** indicate recorded completion dates only; they do not imply task duration or dependency order.", "- **Planned milestones** remain planned until the source milestone CSV is updated.", "- **Source of truth:** update the task log or milestone CSV, then run `python documentation/project_management/generate_gantt.py`.", ""])  # Add interpretation and maintenance notes.
    return "\n".join(lines)  # Return generated Markdown.

# This is what's happening: generate GANTT.md from the maintained source files.
def main() -> None:
    """Generate the project Gantt document."""
    document = render(read_tasks(), read_milestones())  # Load, validate, and render records.
    with OUTPUT.open("w", encoding="utf-8") as output_file:  # Open output safely.
        output_file.write(document)  # Write generated Markdown.

if __name__ == "__main__":  # Run only when executed directly.
    main()  # Regenerate GANTT.md.
