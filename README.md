# Day 1 — Guarded Maintenance Assistant

## Objective
Build a first-line apartment maintenance assistant that stays within scope and gives safe, practical next steps.

## Tasks
1. Configure the Groq client using `GROQ_API_KEY`.
2. Create a system instruction that limits the assistant to apartment maintenance.
3. Add a lightweight prompt-guard check before sending user text to the assistant.
4. Handle missing keys and API errors clearly.
5. Test normal requests, unrelated questions, and unsafe/emergency scenarios.

## Run
`python "Day 1/task_1.py"`

## Expected learning
LLM API calls, role-based messages, guardrails, environment variables, and exception handling.

## Acceptance checklist
- [ ] Key is read from `.env`, not hard-coded.
- [ ] The assistant stays focused on apartment maintenance.
- [ ] Out-of-scope requests are redirected.
- [ ] Emergency wording prompts the user to contact emergency services/building security.
