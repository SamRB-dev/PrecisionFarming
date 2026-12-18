#!/usr/bin/env python3
"""Build the project Gantt from the task log and milestone schedule."""

import csv
import re
from datetime import datetime
from pathlib import Path

# This is what's happening: define the repository files and supported date formats.
ROOT = Path(__file__).resolve().parents[2]  # Resolve the repository root from this script.
TASK_LOG = ROOT / "documentation" / "TASK_LOG.md"  # Locate the source of completed work.
MILESTONES = ROOT / "documentation" / "project_management" / "milestones.csv"  # Locate planned work.
OUTPUT = ROOT / "documentation" / "project_management" / "GANTT.md"  # Set the generated chart path.
DATE_FORMATS = ("%d %b %Y", "%d %B %Y", "%Y-%m-%d")  # Accept the date formats used in project records.

# This is what's happening: convert a recorded date into ISO format for the Gantt chart.
def parse_date(value: str) -> str:
    """Return an ISO date, or an empty string when the value is not a supported date."""
    normalized = value.strip()  # Remove surrounding whitespace before parsing.
    for date_format in DATE_FORMATS:  # Try each supported source format in order.
        try:
            return datetime.strptime(normalized, date_format).date().isoformat()  # Normalize a valid date.
        except ValueError:
            continue  # Try the next supported format when parsing fails.
    return ""  # Leave missing or unrecognized dates out of the completed schedule.

# This is what's happening: read completed work from the authoritative task log.
def read_task_log() -> list[tuple[str, str, str, str, str, str]]:
    """Extract completed task rows and their recorded owners from the task log."""
    rows = []  # Store the completed schedule entries.
    section = ""  # Track the current task-log section for provenance.
    for line in TASK_LOG.read_text(encoding="utf-8").splitlines():  # Process the task log line by line.
        if line.startswith("## Task "):  # Detect a new task section.
            section = line.lstrip("# ").strip()  # Retain the section title for the row notes.
        if not line.strip().startswith("|"):  # Ignore lines outside Markdown tables.
            continue  # Move to the next task-log line.
        columns = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split the table row into cells.
        if not columns or columns[0] == "Name":  # Ignore empty rows and table headers.
            continue  # Move to the next task-log line.
        if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in columns):  # Detect Markdown separators.
            continue  # Move to the next task-log line.
        if len(columns) < 4:  # Ensure the row has owner, task, completion date, and deadline.
            continue  # Ignore incomplete table rows.
        owner, task, completed, _deadline = columns[:4]  # Read the task fields used by the chart.
        completion_date = parse_date(completed)  # Normalize the recorded completion date.
        if not completion_date:  # Do not mark work complete without a completion date.
            continue  # Move to the next task-log line.
        rows.append((task, owner, completion_date, completion_date, "done", f"{section} — Task log"))  # Record completed work.
    return rows  # Return only task-log entries with recorded completion dates.

# This is what's happening: read planned milestones independently from completed tasks.
def read_milestones() -> list[tuple[str, str, str, str, str, str]]:
    """Load planned milestones from the project-management CSV."""
    with MILESTONES.open(encoding="utf-8", newline="") as file:  # Open the CSV with newline handling.
        reader = csv.DictReader(file)  # Map each milestone row by its column name.
        required = {"Task", "Owner", "Start", "End", "Status", "Notes"}  # Define required milestone columns.
        if not required.issubset(reader.fieldnames or []):  # Validate the CSV structure.
            raise ValueError(f"{MILESTONES} must contain columns: {', '.join(sorted(required))}")  # Fail with a specific message.
        return [(row["Task"], row["Owner"], row["Start"], row["End"], row["Status"], row["Notes"]) for row in reader]  # Return milestone records.

# This is what's happening: create safe, readable labels for Mermaid task names.
def clean_mermaid(value: str) -> str:
    """Remove punctuation unsupported by the simplified Mermaid labels."""
    return re.sub(r"[^A-Za-z0-9 _.-]", "", value).replace("  ", " ").strip()[:70]  # Normalize and limit the label.

# This is what's happening: combine the sources and write the Markdown Gantt.
def main() -> None:
    """Generate the project schedule without commit-history or upload-statistics sections."""
    rows = read_task_log() + read_milestones()  # Keep completion evidence separate from future planning.
    lines = [  # Start the Markdown document and schedule table.
        "# Autonomous Systems B — Project Gantt",
        "",
        "> Generated from documentation/TASK_LOG.md and milestones.csv. Completed work is sourced from the task log; planned milestones are maintained separately.",
        "",
        "## Schedule",
        "",
        "| Task | Owner | Start | End | Status | Notes |",
        "|---|---|---|---|---|---|",
    ]
    for task, owner, start, end, status, note in rows:  # Add each completed task or planned milestone.
        lines.append("| " + " | ".join((task, owner, start, end, status, note)) + " |")  # Write its schedule row.
    fence = "`" * 3  # Build a Markdown code fence for the Mermaid chart.
    lines.extend(["", "## Timeline", "", fence + "mermaid", "gantt", "    title ASB project schedule", "    dateFormat YYYY-MM-DD", "    axisFormat %d %b"])  # Start the Mermaid Gantt.
    for task, owner, start, end, status, _note in rows:  # Add a chart line for each schedule row.
        label = clean_mermaid(f"{task} - {owner}")  # Create the display label.
        state = "done" if status.lower() == "done" else ("crit" if status.lower() == "official" else "")  # Map status to Mermaid syntax.
        tag = state + ", " if state else ""  # Add a Mermaid status tag only when applicable.
        lines.append(f"    {label} :{tag}{start}, {end}")  # Append the task interval.
    lines.extend([  # Document the schedule's source and interpretation.
        "",
        fence,
        "",
        "## Notes and evidence",
        "- Completed entries and contributor names are parsed from the task tables in documentation/TASK_LOG.md.",
        "- Task-log rows without completion dates are excluded from the completed schedule.",
        "- Planned milestones come from milestones.csv and are not represented as completed.",
        "- Milestone dates are planning windows unless the notes identify an official deadline.",
        "- This chart intentionally excludes Git upload statistics and member task mapping.",
        "",
    ])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")  # Write the generated Markdown file.

if __name__ == "__main__":  # Run generation only when invoked as a script.
    main()  # Refresh the Gantt document.
