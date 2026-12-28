# Maki People Operations Lifecycle Tracker

Synthetic learning project. This repository uses synthetic demo data only and was built for learning and portfolio practice. It is not production finance software and contains no real company, customer or employee data.

## Purpose

Onboarding, offboarding, employee records and contract legal tracking for a small people operations team.

## Features

- Builds onboarding task lists from start date, team and contract type with clear owners
- Tracks offboarding steps such as access removal, equipment return and final documents
- Checks employee records for missing contract, identity, payroll and emergency contact fields
- Flags contract renewals, probation ends and legal deadlines inside a chosen warning window
- Summarises open tasks by owner so people operations follow up does not depend on memory

## How to run

```bash
python3 main.py
```

## How to test

```bash
python3 -m unittest test_main.py -v
```

## Architecture

```mermaid
flowchart LR
    A[Employee record] --> B[Record completeness check]
    A --> C[Onboarding tasks]
    A --> D[Offboarding tasks]
    A --> E[Contract and legal deadlines]
    B --> F[People ops action list]
    C --> F
    D --> F
    E --> F
```

Employee records stay as plain dictionaries. Task generation is rule based and deterministic, record checks return missing fields only, and deadline flags are separated from task creation for easy review.

## Files

- `main.py` contains the deterministic standard library implementation and demo.
- `test_main.py` contains three unit tests for the core logic.
- `ARCHITECTURE.md` explains design choices, data flow and limitations.
- `config.json` holds the small set of review thresholds and settings.

## Limitations

- Demo data is synthetic and small, so results show logic rather than real finance performance.
- Excel and Sheets remain the review surface for a finance team, this code supports clean inputs and checks.
- A real deployment would need access control, audit history, backups and finance owner approval.
