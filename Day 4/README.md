# Day 4 — Structured Maintenance Ticket Workflow

## Objective
Turn a resident's issue into a validated ticket and provide small tools for support information and ticket creation.

## Tasks
1. Define a Pydantic ticket model with required fields and validation.
2. Implement tools for support hours, required ticket fields, and ticket creation.
3. Persist tickets to a local CSV file for this prototype.
4. Add a command-line flow that collects and validates the details.
5. Explain how the CSV adapter could later be replaced by a database or property-management API.

## Run
`python "Day 4/task_4.py"`

## Acceptance checklist
- [ ] Ticket fields are validated.
- [ ] Priority is constrained to an allowed set.
- [ ] Ticket IDs are generated locally.
- [ ] A successful save is confirmed only after writing the record.
