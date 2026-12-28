"""People operations lifecycle tracker.

Deterministic, standard library only. Synthetic demo data only.
No real employee data is used anywhere in this project.
"""
from datetime import date, timedelta


def parse_date(value):
    if isinstance(value, date):
        return value
    year, month, day = str(value).split("-")
    return date(int(year), int(month), int(day))


REQUIRED_FIELDS = ["name", "team", "contract_type", "start_date",
                   "contract_signed", "payroll_details", "emergency_contact"]


def record_gaps(employee):
    """Return required record fields that are missing or empty."""
    return [field for field in REQUIRED_FIELDS if not employee.get(field)]


def onboarding_tasks(employee):
    """Create dated onboarding tasks from the employee start date."""
    start = parse_date(employee["start_date"])
    plan = [
        ("Send contract for signature", start - timedelta(days=7), "People Ops"),
        ("Create accounts and access", start - timedelta(days=2), "IT"),
        ("Prepare equipment", start - timedelta(days=1), "IT"),
        ("First day welcome and team intro", start, "Manager"),
        ("Confirm payroll details", start + timedelta(days=5), "Finance"),
        ("Probation check in", start + timedelta(days=30), "Manager"),
    ]
    return [{"employee": employee["name"], "task": task, "due": due.isoformat(),
             "owner": owner, "type": "onboarding"} for task, due, owner in plan]


def offboarding_tasks(employee):
    """Create dated offboarding tasks from the employee end date."""
    end = parse_date(employee["end_date"])
    plan = [
        ("Confirm final working day and notice terms", end - timedelta(days=14), "People Ops"),
        ("Plan handover of open work", end - timedelta(days=7), "Manager"),
        ("Collect equipment", end, "IT"),
        ("Remove system access", end, "IT"),
        ("Prepare final payroll and documents", end + timedelta(days=5), "Finance"),
    ]
    return [{"employee": employee["name"], "task": task, "due": due.isoformat(),
             "owner": owner, "type": "offboarding"} for task, due, owner in plan]


def deadline_flags(employees, today, warning_days=30):
    """Flag contract and probation deadlines inside the warning window."""
    today = parse_date(today)
    flags = []
    for employee in employees:
        for field, label in (("contract_end", "contract end"),
                             ("probation_end", "probation end")):
            if employee.get(field):
                due = parse_date(employee[field])
                days_left = (due - today).days
                if 0 <= days_left <= warning_days:
                    flags.append({"employee": employee["name"], "deadline": label,
                                  "due": employee[field], "days_left": days_left})
    return sorted(flags, key=lambda item: item["days_left"])


def open_tasks_by_owner(tasks, today):
    """Count tasks due on or before today, grouped by owner."""
    today = parse_date(today)
    counts = {}
    for task in tasks:
        if parse_date(task["due"]) <= today:
            counts[task["owner"]] = counts.get(task["owner"], 0) + 1
    return counts


def demo_employees():
    return [
        {"name": "Employee A", "team": "Finance", "contract_type": "Internship",
         "start_date": "2026-02-02", "contract_signed": True,
         "payroll_details": True, "emergency_contact": True,
         "probation_end": "2026-03-04", "contract_end": "2026-07-31"},
        {"name": "Employee B", "team": "Product", "contract_type": "Permanent",
         "start_date": "2025-09-01", "contract_signed": True,
         "payroll_details": False, "emergency_contact": "",
         "probation_end": "2026-02-15", "contract_end": ""},
        {"name": "Employee C", "team": "Operations", "contract_type": "Fixed term",
         "start_date": "2025-08-04", "end_date": "2026-02-27",
         "contract_signed": True, "payroll_details": True,
         "emergency_contact": True, "contract_end": "2026-02-27"},
    ]


def main():
    employees = demo_employees()
    print("People operations lifecycle tracker")
    for employee in employees:
        gaps = record_gaps(employee)
        print(employee["name"], "record gaps:", gaps if gaps else "none")
    tasks = onboarding_tasks(employees[0]) + offboarding_tasks(employees[2])
    for task in tasks:
        print(task["due"], task["type"], task["task"], "owner", task["owner"])
    print("Deadline flags:", deadline_flags(employees, "2026-02-01"))
    print("Open tasks by owner on 2026-02-02:", open_tasks_by_owner(tasks, "2026-02-02"))


if __name__ == "__main__":
    main()
