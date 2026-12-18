#!/usr/bin/env python3
import csv
import re
from datetime import datetime
from pathlib import Path

# This is what's happening: define repository files and schedule formatting rules.
ROOT = Path(__file__).resolve().parents[2]  # Resolve the repository root.
TASK_LOG = ROOT / "documentation" / "TASK_LOG.md"  # Locate completed-work records.
MILESTONES = ROOT / "documentation" / "project_management" / "milestones.csv"  # Locate planned milestones.
OUTPUT = ROOT / "documentation" / "project_management" / "GANTT.md"  # Locate the generated schedule.
DATE_FORMATS = ("%d %b %Y", "%d %B %Y", "%Y-%m-%d")  # Support the dates used by project sources.
MIN_TASK_LOG_COLUMNS = 4  # Require the expected task-log table fields.
SECTION_LABELS = {"Task 1": "Dataset and annotation preparation", "Task 2: Scenario based task": "Autonomous system scenarios", "Task 3: Auto labelling and segmentation": "AI pipeline and model evaluation"}  # Group completed work by project phase.
SHORT_LABELS = {  # Keep chart labels short while preserving full names in the schedule table.
    "Work package A: Sampling, observations, and manifest": "Sampling and dataset manifest",
    "Work package B: Classes, annotations, and tool comparison table": "Classes and annotation comparison",
    "Individual annotation samples": "Individual annotation samples",
    "SC 01: Field Survey and Weed Detection using a Drone, UPPAAL and SysML": "SC-01 Drone field survey",
    "SC 02: Task Coordination and Weed Removal": "SC-02 Task coordination",
    "SC 03: Communication Failure": "SC-03 Communication recovery",
    "Additional image annotation and inspection for model training": "Additional image annotation",
    "Automated labelling and learning pipeline": "Automated labelling pipeline",
    "Integrated coordinated autonomous vehicles and DL": "Vehicle and DL integration",
    "Competition demo preparation and rehearsal": "Competition demo rehearsal",
    "Final scientific documentation": "Final scientific documentation",
    "Final review packaging submission": "Final review and submission",
}  # Define labels for the chart's long task names.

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
    return ""  # Leave missing or unrecognized dates out of the schedule.

# This is what's happening: normalize known formatting issues without changing task meaning.
def normalize_task(value: str) -> str:
    """Correct spacing and capitalization inconsistencies in task names."""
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
        normalized = normalized.replace(source, replacement)  # Preserve the task's meaning.
    return normalized  # Return the cleaned description.

# This is what's happening: read completed work with its originating task-log section.
def read_task_log() -> list[tuple[str, str, str, str, str]]:
    """Read completed tasks while retaining their phase for chart grouping."""
    rows = []  # Store completed schedule entries.
    section = ""  # Track the current task-log section.
    with TASK_LOG.open("r", encoding="utf-8") as task_log_file:  # Open the task log safely.
        task_log_lines = task_log_file.readlines()  # Read source lines.
    for line in task_log_lines:  # Process the task log line by line.
        if line.startswith("## Task "):  # Detect a new task section.
            section = line.lstrip("# ").strip()  # Retain the section title.
        if not line.strip().startswith("|"):  # Ignore lines outside Markdown tables.
            continue  # Move to the next line.
        columns = [cell.strip() for cell in line.strip().strip("|").split("|")]  # Split the table row.
        if not columns or columns[0] == "Name":  # Ignore empty rows and headers.
            continue  # Move to the next line.
        if all(re.fullmatch(r":?-{2,}:?", cell or "-") for cell in columns):  # Detect Markdown separators.
            continue  # Move to the next line.
        if len(columns) < MIN_TASK_LOG_COLUMNS:  # Validate the expected columns.
            continue  # Ignore incomplete rows.
        task = normalize_task(columns[1])  # Clean the task description.
        completed = parse_date(columns[2])  # Normalize the completion date.
        if not completed:  # Require recorded completion evidence.
            continue  # Do not infer completion from an assignment or deadline.
        if not task:  # Require a task description.
            raise ValueError(f"Missing task description in {section}.")  # Fail with source context.
        rows.append((task, completed, completed, "done", section))  # Keep phase information for grouping.
    return rows  # Return completed tasks only.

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

# This is what's happening: generate concise labels for the visual timeline.
def chart_label(task: str) -> str:
    """Return a short Mermaid-safe label for a schedule task."""
    label = SHORT_LABELS.get(task, task)  # Prefer a curated short label.
    cleaned = re.sub(r"[^A-Za-z0-9 _.-]", "", label)  # Remove punctuation unsupported by the chart syntax.
    return re.sub(r"\s+", " ", cleaned).strip()[:52]  # Normalize whitespace and cap label length.

# This is what's happening: render the schedule table and grouped Mermaid timeline.
def main() -> None:
    """Generate a readable timeline and detailed schedule from source records."""
    completed = read_task_log()  # Read work with recorded completion dates.
    planned = read_milestones()  # Read forward-looking milestone windows.
    rows = completed + planned  # Preserve source order and status separation.
    lines = [  # Start the generated Markdown document.
        "# Autonomous Systems B — Project Gantt",
        "",
        "> A compact view of completed work and upcoming milestones. Generated from TASK_LOG.md and milestones.csv.",
        "",
        "## At a glance",
        "",
        f"- **{len(completed)} completed records** with dates recorded in the task log.",
        f"- **{len(planned)} planned milestones**; these are not marked as completed.",
        "- Completed entries are plotted on their recorded completion dates, not as inferred work durations.",
        "",
        "## Timeline",
        "",
        "```mermaid",
        "gantt",
        "    title Autonomous Systems B",
        "    dateFormat YYYY-MM-DD",
        "    axisFormat %d %b",
        "    tickInterval 1week",
        "    todayMarker off",
    ]
    completed_groups: dict[str, list[tuple[str, str, str, str, str]]] = {}  # Group completed work by task-log phase.
    for row in completed:  # Preserve task order inside each phase.
        completed_groups.setdefault(row[4], []).append(row)  # Add the task to its source phase.
    for source_section, group_rows in completed_groups.items():  # Render each completed phase as a separate section.
        section_name = SECTION_LABELS.get(source_section, source_section)  # Use a readable section heading.
        lines.append(f"    section {section_name}")  # Separate work packages visually.
        for task, start, _end, _status, _source in group_rows:  # Render each recorded completion.
            lines.append(f"    {chart_label(task)} :done, {start}, 1d")  # Use a one-day marker for a completion date, not a duration claim.
    lines.extend(["", "    section Planned milestones"])  # Visually separate future work from completed records.
    for task, start, end, status, _note in planned:  # Render planned milestone windows.
        label = chart_label(task)  # Use a short label in the chart.
        if start == end:  # Treat a single-date target as a milestone marker.
            lines.append(f"    {label} :milestone, {start}, 0d")  # Display a point milestone.
        else:  # Preserve a multi-day planning window.
            lines.append(f"    {label} :{start}, {end}")  # Display the full planned interval.
    lines.extend([  # Add the detailed source table beneath the visual timeline.
        "```",
        "",
        "## Schedule details",
        "",
        "| Task | Date / window | Status | Source / note |",
        "|---|---|---|---|",
    ])
    for task, start, end, status, source in rows:  # Include full task names and provenance.
        date_text = start if start == end else f"{start} → {end}"  # Avoid repeating a single date.
        source_text = source if status == "done" else source  # Retain task-log phase or milestone note.
        lines.append(f"| {task} | {date_text} | {status} | {source_text} |")  # Write the schedule record.
    lines.extend([  # Explain interpretation and source limitations.
        "",
        "## Reading the chart",
        "- **Completed:** dates are completion dates recorded in TASK_LOG.md; they do not represent task start dates or durations.",
        "- **Planned:** date ranges come from milestones.csv and remain planning windows unless a note identifies an official deadline.",
        "- **Evidence:** completion status is only inferred from a dated task-log entry. Planned milestones are never promoted automatically.",
        "- **Ownership:** individual assignments are kept in TASK_LOG.md rather than repeated in the timeline.",
        "",
        "Update TASK_LOG.md or milestones.csv, then regenerate this file with `python documentation/project_management/generate_gantt.py`.",
        "",
    ])
    with OUTPUT.open("w", encoding="utf-8") as output_file:  # Open the generated document safely.
        output_file.write("\n".join(lines))  # Write the complete schedule.

if __name__ == "__main__":  # Run generation only when invoked directly.
    main()  # Refresh the generated Gantt.
