# Day 5 — FAQ Retrieval Assistant with RAG and Conversation Memory

## Objective
Answer recurring building questions from an approved FAQ file and preserve state across turns.

## Tasks
1. Create a small sample FAQ knowledge base.
2. Split and embed FAQ documents into ChromaDB.
3. Implement a retrieval tool called `search_fixmate_faq`.
4. Build a LangGraph flow that retrieves context and drafts a grounded answer.
5. Use an in-memory checkpointer and `thread_id` to retain conversation state during the process.

## Run
`python "Day 5/task_5.py"`

## Acceptance checklist
- [ ] FAQ content is clearly marked as sample data.
- [ ] Retrieval returns relevant snippets.
- [ ] Answers say when the FAQ does not contain the information.
- [ ] A thread ID is reused for follow-up questions.
