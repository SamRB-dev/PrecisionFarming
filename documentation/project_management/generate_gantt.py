#!/usr/bin/env python3
import csv
import re
from datetime import datetime
from pathlib import Path

# This is what's happening: define repository files and source-format constraints.
ROOT = Path(__file__).resolve().parents[2]  # Resolve the repository root.
TASK_LOG = ROOT / "documentation" / "TASK_LOG.md"  # Locate completed-work records.
MILESTONES = ROOT / "documentation" / "project_management" / "milestones.csv"  # Locate planned milestones.
OUTPUT = ROOT / "documentation" / "project_management" / "GANTT.md"  # Locate the generated schedule.
DATE_FORMATS = ("%d %b %Y", "%d %B %Y", "%Y-%m-%d")  # Support the dates used by project sources.
MIN_TASK_LOG_COLUMNS = 4  # Require task, completion date, and deadline fields.
SECTION_LABELS = {"Task 1": "Task 1 — Dataset and annotation preparation", "Task 2: Scenario based task": "Task 2 — Scenario-based system modelling", "Task 3: Auto labelling and segmentation": "Task 3 — Auto-labelling and segmentation"}  # Preserve the task-log work packages.

# This is what's happening: normalize a recorded date or reject an invalid input type.
def parse_date(value: str) -> str:
    """Return a normalized ISO date, or an empty string for unsupported input."""
    if not isinstance(value, str):  # Validate the input type.
        raise TypeError("Date values must be strings.")  # Fail with a specific input error.
    normalized = value.strip()  # Remove surrounding whitespace.
    for date_format in DATE_FORMATS:  # Try each supported source format.
        try:
            return datetime.strptime(normalized, date_format).date().isoformat()  # Normalize a valid date.
        except ValueError:
            continue  # Try the next supported format.
    return ""  # Leave missing or unrecognized dates unchanged by the caller.

# This is what's happening: clean task labels for Mermaid without abbreviating the work description.
def clean_mermaid(value: str) -> str:
    """Remove Mermaid-sensitive punctuation while retaining the complete task wording."""
    if not isinstance(value, str) or not value.strip():  # Validate the task label.
        raise ValueError("Task labels must be non-empty strings.")  # Fail with a clear error.
    cleaned = re.sub(r"[:|]", " ", value)  # Replace Mermaid-sensitive separators.
    return re.sub(r"\s+", " ", cleaned).strip()  # Normalize whitespace without truncating the label.

# This is what's happening: extract all dated task-log rows and their recorded deadlines.
def read_task_log() -> list[tuple[str, str, str, str, str]]:
    """Read each completed task with its completion date, deadline, and phase."""
    rows = []  # Store completed task records.
    section = ""  # Track the current task-log section.
    with TASK_LOG.open("r", encoding="utf-8") as task_log_file:  # Open the task log safely.
        task_log_lines = task_log_file.readlines()  # Read source lines.
    for line in task_log_lines:  # Process the task log line by line.
        if line.startswith("## Task "):  # Detect a new work package.
            section = line.lstrip("# ").strip()  # Retain the section title.
        if not line.strip().startswith("|"):  # Ignore lines outside Markdown tables.
            continue  # Move to the next line.
        columns = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split the table row.
        if not columns or columns[0] == "Name":  # Ignore empty rows and table headers.
            continue  # Move to the next line.
        if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in columns):  # Detect Markdown separators.
            continue  # Move to the next line.
        if len(columns) < MIN_TASK_LOG_COLUMNS:  # Validate the expected task-log columns.
            continue  # Ignore incomplete rows.
        task = columns[1]  # Preserve the full task description exactly as recorded.
        completed = parse_date(columns[2])  # Normalize the completion date.
        deadline = columns[3]  # Preserve exact deadline wording, including relative dates.
        if not completed:  # Require a recorded completion date.
            continue  # Do not infer completion.
        if not task:  # Require a task description.
            raise ValueError(f"Missing task description in {section}.")  # Fail with source context.
        rows.append((task, completed, completed, "done", f"{section} — deadline: {deadline}"))  # Retain all source fields.
    return rows  # Return every dated task-log entry.

# This is what's happening: load and validate forward-looking milestones.
def read_milestones() -> list[tuple[str, str, str, str, str]]:
    """Read planned milestones and validate names, dates, and statuses."""
    required = {"Task", "Start", "End", "Status", "Notes"}  # Define required CSV columns.
    rows = []  # Store validated milestone entries.
    with MILESTONES.open("r", encoding="utf-8", newline="") as milestone_file:  # Open the CSV safely.
        reader = csv.DictReader(milestone_file)  # Map records by column name.
        if not required.issubset(reader.fieldnames or []):  # Validate the CSV structure.
            raise ValueError(f"{MILESTONES} must contain columns: {', '.join(sorted(required))}")  # Report missing columns.
        for row in reader:  # Validate each milestone.
            task = (row.get("Task") or "").strip()  # Read its name.
            start = parse_date(row.get("Start") or "")  # Normalize the start date.
            end = parse_date(row.get("End") or "")  # Normalize the end date.
            status = (row.get("Status") or "").strip().lower()  # Normalize status text.
            note = (row.get("Notes") or "").strip()  # Read its planning note.
            if not task or not start or not end or status not in {"planned", "done", "official"}:  # Validate required values.
                raise ValueError(f"Invalid milestone record: {row}")  # Report the full source row.
            if end < start:  # Ensure the interval is chronologically valid.
                raise ValueError(f"Milestone end date precedes start date: {task}")  # Identify the affected milestone.
            rows.append((task, start, end, status, note))  # Keep the validated milestone.
    return rows  # Return all planned milestones.

# This is what's happening: generate a full task timeline and detailed source schedule.
def main() -> None:
    """Generate a detailed Gantt while preserving task-log names and deadlines."""
    completed = read_task_log()  # Read all completed task records.
    planned = read_milestones()  # Read all forward-looking milestone records.
    lines = [  # Start the generated Markdown document.
        "# Autonomous Systems B — Project Gantt",
        "",
        "> Full task-level timeline generated from `TASK_LOG.md` and `milestones.csv`. Task names and deadlines are retained from the source records.",
        "",
        "## At a glance",
        "",
        f"- **{len(completed)} completed tasks** with recorded completion dates.",
        f"- **{len(planned)} planned milestones**; these remain separate from completed work.",
        "- Completed tasks are shown as date markers because the task log records completion dates, not start dates or durations.",
        "",
        "## Timeline",
        "",
        "```mermaid",
        "gantt",
        "    title Autonomous Systems B — task-level schedule",
        "    dateFormat YYYY-MM-DD",
        "    axisFormat %d %b",
        "    tickInterval 1week",
        "    todayMarker off",
    ]
    grouped: dict[str, list[tuple[str, str, str, str, str]]] = {}  # Group tasks by their original task-log section.
    for row in completed:  # Preserve the order of the source records.
        grouped.setdefault(row[4].split(" — deadline:")[0], []).append(row)  # Group by source phase.
    for section, tasks in grouped.items():  # Render each task-log phase.
        lines.append(f"    section {SECTION_LABELS.get(section, section)}")  # Retain the phase structure.
        for task, start, _end, _status, _source in tasks:  # Render every full task description.
            lines.append(f"    {clean_mermaid(task)} :done, {start}, 1d")  # Mark the recorded completion date.
    lines.extend(["", "    section Planned milestones"])  # Separate future targets from completed work.
    for task, start, end, _status, _note in planned:  # Render every planned milestone.
        if start == end:  # Identify a single-date target.
            lines.append(f"    {clean_mermaid(task)} :milestone, {start}, 0d")  # Render it as a milestone.
        else:  # Preserve a multi-day planning window.
            lines.append(f"    {clean_mermaid(task)} :{start}, {end}")  # Render the full planning interval.
    lines.extend([  # Start the full schedule table.
        "```",
        "",
        "## Full task log",
        "",
        "| Work package | Task (as recorded) | Date completed | Deadline | Status |",
        "|---|---|---|---|---|",
    ])
    for task, start, _end, status, source in completed:  # Include every completed task and deadline.
        section, deadline = source.split(" — deadline:", 1)  # Separate phase from deadline metadata.
        lines.append(f"| {section} | {task} | {start} | {deadline} | {status} |")  # Preserve source wording.
    lines.extend([  # Add the planned milestone records.
        "",
        "## Planned milestones",
        "",
        "| Milestone | Target window | Status | Notes |",
        "|---|---|---|---|",
    ])
    for task, start, end, status, note in planned:  # Include all future targets.
        window = start if start == end else f"{start} → {end}"  # Format a date or planning window.
        lines.append(f"| {task} | {window} | {status} | {note} |")  # Retain milestone context.
    lines.extend([  # Explain schedule interpretation and source limitations.
        "",
        "## Reading the chart",
        "- **Completed tasks:** each marker represents the recorded completion date. The task log does not provide start dates, so no task duration is inferred.",
        "- **Deadlines:** the full task log deadline wording is reproduced in the table. Relative deadlines such as “Before Christmas” are not converted into invented dates.",
        "- **Planned milestones:** dates and notes come from `milestones.csv`; they are not marked as completed.",
        "- **Source of truth:** update `TASK_LOG.md` for completed work and `milestones.csv` for planned milestones, then regenerate this file with `python documentation/project_management/generate_gantt.py`.",
        "",
    ])
    with OUTPUT.open("w", encoding="utf-8") as output_file:  # Open the generated document safely.
        output_file.write("\n".join(lines))  # Write the complete Gantt document.

if __name__ == "__main__":  # Run generation only when invoked directly.
    main()  # Refresh the generated Gantt.
