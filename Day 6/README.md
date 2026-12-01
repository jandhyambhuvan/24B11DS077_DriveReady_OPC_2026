# Day 6 — Intent Classification and Conditional Routing

## Objective
Create a workflow that classifies a resident's message and routes it to maintenance guidance, FAQ assistance, or a safe fallback.

## Tasks
1. Define a Pydantic intent schema.
2. Use the Groq chat model's structured-output capability to classify intent.
3. Build a LangGraph with separate maintenance, FAQ, other, and emergency nodes.
4. Route with conditional edges based on the classification.
5. Test examples from all four paths.

## Run
`python "Day 6/task_6.py"`

## Acceptance checklist
- [ ] Classification output is schema-validated.
- [ ] Emergency language is checked before ordinary routing.
- [ ] Each route produces a distinct response.
- [ ] Uncertain requests are directed to building management.
