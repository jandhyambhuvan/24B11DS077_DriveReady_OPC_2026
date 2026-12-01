# Day 2 — Conversational Assistant with Memory

## Objective
Extend the Day 1 assistant so a resident can ask follow-up questions without repeating context.

## Tasks
1. Use the OpenAI Python SDK with Groq's OpenAI-compatible base URL.
2. Keep a conversation history with system and user/assistant messages.
3. Implement a sliding history window to control token usage.
4. Add a reusable `chat()` function and clear API error handling.
5. Test follow-up questions and verify that old turns are trimmed.

## Run
`python "Day 2/task_2.py"`

## Acceptance checklist
- [ ] Uses `GROQ_API_KEY`.
- [ ] Preserves recent conversation context.
- [ ] Keeps the system message when trimming history.
- [ ] Handles empty input and API failures.
