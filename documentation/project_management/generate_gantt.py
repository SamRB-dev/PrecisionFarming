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
MIN_TASK_LOG_COLUMNS = 4  # Require owner, task, completion date, and deadline columns.
MERMAID_LABEL_MAX_LENGTH = 70  # Keep generated Mermaid task labels readable.

# This is what's happening: normalize a recorded date or reject an invalid input type.
def parse_date(value: str) -> str:
    """Return a normalized ISO date, or an empty string for a missing/unsupported date."""
    if not isinstance(value, str):  # Validate the input type at the function boundary.
        raise TypeError("Date values must be strings.")  # Fail with a specific input error.
    normalized = value.strip()  # Remove surrounding whitespace before parsing.
    for date_format in DATE_FORMATS:  # Try each supported source format in order.
        try:
            return datetime.strptime(normalized, date_format).date().isoformat()  # Normalize a valid date.
        except ValueError:
            continue  # Try the next supported format when parsing fails.
    return ""  # Leave missing or unrecognized task-log dates out of completed work.

# This is what's happening: normalize known formatting issues in task-log descriptions.
def normalize_task(value: str) -> str:
    """Improve spacing and capitalization without changing task meaning."""
    replacements = {  # Correct only formatting inconsistencies found in the task log.
        "documentation(SugarBeet": "documentation (SugarBeet",
        "Dataset.zip)Model training": "Dataset.zip) and model training",
        "traceability,Use-case": "traceability; use-case",
        "(Uppaal, sysml)": "(UPPAAL, SysML)",
        "class-ID": "class ID",
        "Dataset Compilation:": "Dataset compilation:",
    }
    normalized = value.strip()  # Remove accidental leading and trailing whitespace.
    for source, replacement in replacements.items():  # Apply each documented text correction.
        normalized = normalized.replace(source, replacement)  # Keep the original task meaning intact.
    return normalized  # Return the cleaned task description.

# This is what's happening: extract completed tasks from the task log without member mappings.
def read_task_log() -> list[tuple[str, str, str, str, str]]:
    """Read task names and completion dates while omitting individual task owners."""
    rows = []  # Store completed schedule entries.
    section = ""  # Track the current task-log section for provenance.
    with TASK_LOG.open("r", encoding="utf-8") as task_log_file:  # Open the task log safely.
        task_log_lines = task_log_file.readlines()  # Read source lines within the context manager.
    for line in task_log_lines:  # Process the task log line by line.
        if line.startswith("## Task "):  # Detect a new task section.
            section = line.lstrip("# ").strip()  # Retain the section title for row notes.
        if not line.strip().startswith("|"):  # Ignore lines outside Markdown tables.
            continue  # Move to the next task-log line.
        columns = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split the table row into cells.
        if not columns or columns[0] == "Name":  # Ignore empty rows and table headers.
            continue  # Move to the next task-log line.
        if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in columns):  # Detect Markdown separators.
            continue  # Move to the next task-log line.
        if len(columns) < MIN_TASK_LOG_COLUMNS:  # Reject rows without the expected task-log fields.
            continue  # Ignore incomplete table rows.
        task = normalize_task(columns[1])  # Clean formatting without using the owner field.
        completed = parse_date(columns[2])  # Normalize the recorded completion date.
        if not completed:  # Do not mark work complete without a recorded completion date.
            continue  # Move to the next task-log line.
        if not task:  # Require a task description for every completed entry.
            raise ValueError(f"Missing task description in {section}.")  # Fail with source context.
        rows.append((task, completed, completed, "done", f"{section}: Task log"))  # Store completion evidence without an owner.
    return rows  # Return only task-log entries with recorded completion dates.

# This is what's happening: load and validate the forward-looking milestone source.
def read_milestones() -> list[tuple[str, str, str, str, str]]:
    """Read planned milestones and validate their names, dates, and status fields."""
    required = {"Task", "Start", "End", "Status", "Notes"}  # Define the required CSV columns.
    rows = []  # Store validated milestone entries.
    with MILESTONES.open("r", encoding="utf-8", newline="") as milestone_file:  # Open the CSV safely.
        reader = csv.DictReader(milestone_file)  # Map each record by its column name.
        if not required.issubset(reader.fieldnames or []):  # Validate the CSV structure.
            raise ValueError(f"{MILESTONES} must contain columns: {', '.join(sorted(required))}")  # Report missing columns.
        for row in reader:  # Validate and process each milestone record.
            task = (row.get("Task") or "").strip()  # Read the milestone name.
            start = parse_date(row.get("Start") or "")  # Normalize the milestone start date.
            end = parse_date(row.get("End") or "")  # Normalize the milestone end date.
            status = (row.get("Status") or "").strip()  # Read the milestone status.
            note = (row.get("Notes") or "").strip()  # Read its planning note.
            if not task or not start or not end or not status:  # Reject incomplete milestone records.
                raise ValueError(f"Invalid milestone record: {row}")  # Report the full source row.
            if end < start:  # Ensure the milestone interval is chronologically valid.
                raise ValueError(f"Milestone end date precedes start date: {task}")  # Report the affected milestone.
            rows.append((task, start, end, status, note))  # Keep validated planning data.
    return rows  # Return all validated milestones.

# This is what's happening: produce labels accepted by the simplified Mermaid Gantt syntax.
def clean_mermaid(value: str) -> str:
    """Remove unsupported punctuation and limit the generated task label length."""
    if not isinstance(value, str) or not value.strip():  # Validate the label input.
        raise ValueError("Mermaid task labels must be non-empty strings.")  # Fail with a clear label error.
    cleaned = re.sub(r"[^A-Za-z0-9 _.-]", "", value)  # Remove punctuation unsupported by the label format.
    return re.sub(r"\s+", " ", cleaned).strip()[:MERMAID_LABEL_MAX_LENGTH]  # Normalize whitespace and limit length.

# This is what's happening: merge completed work and planned milestones into the Markdown Gantt.
def main() -> None:
    """Generate the project schedule without commit-history or member-task sections."""
    rows = read_task_log() + read_milestones()  # Keep completion evidence separate from future planning.
    lines = [  # Start the Markdown document and schedule table.
        "# Autonomous Systems B — Project Gantt",
        "",
        "> Generated from documentation/TASK_LOG.md and milestones.csv. Completed work is sourced from the task log; planned milestones are maintained separately.",
        "",
        "## Schedule",
        "",
        "| Task | Start | End | Status | Notes |",
        "|---|---|---|---|---|",
    ]
    for task, start, end, status, note in rows:  # Add each completed task or planned milestone.
        lines.append("| " + " | ".join((task, start, end, status, note)) + " |")  # Write its schedule row.
    fence = "`" * 3  # Build a Markdown code fence for the Mermaid chart.
    lines.extend(["", "## Timeline", "", fence + "mermaid", "gantt", "    title ASB project schedule", "    dateFormat YYYY-MM-DD", "    axisFormat %d %b"])  # Start the Mermaid Gantt.
    for task, start, end, status, _note in rows:  # Add a chart line for each schedule row.
        label = clean_mermaid(task)  # Create the display label without contributor names.
        state = "done" if status.lower() == "done" else ("crit" if status.lower() == "official" else "")  # Map status to Mermaid syntax.
        tag = state + ", " if state else ""  # Add a Mermaid status tag only when applicable.
        lines.append(f"    {label} :{tag}{start}, {end}")  # Append the task interval.
    lines.extend([  # Document the schedule's source and interpretation.
        "",
        fence,
        "",
        "## Notes and evidence",
        "- Completed task names and dates are parsed from documentation/TASK_LOG.md.",
        "- Task-log rows without completion dates are excluded from the completed schedule.",
        "- Planned milestones come from milestones.csv and are not represented as completed.",
        "- Milestone dates are planning windows unless the notes identify an official deadline.",
        "- Individual task assignments and Git upload statistics are intentionally excluded.",
        "",
    ])
    with OUTPUT.open("w", encoding="utf-8") as output_file:  # Open the generated Markdown file safely.
        output_file.write("\n".join(lines))  # Write the completed Gantt document.

if __name__ == "__main__":  # Run generation only when invoked as a script.
    main()  # Refresh the Gantt document.
