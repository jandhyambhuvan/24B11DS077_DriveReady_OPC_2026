# FixMate AI — 6-Day Project

FixMate AI is a starter SaaS-style apartment maintenance concierge. Residents can describe an issue, receive guided help, search building FAQs, and create structured maintenance tickets. The six days progressively build the assistant from a guarded LLM chat into a routed, tool-using application.

## Project structure

```text
FixMateAI_Complete_6_Day/
├── Day 1/task_1.py
├── Day 2/task_2.py
├── Day 3/task_3.py
├── Day 4/task_4.py
├── Day 5/task_5.py
├── Day 6/task_6.py
├── fixmate_common.py
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env`.
5. Add your Groq key as `GROQ_API_KEY=...`.
6. Run a task from the project root, for example: `python "Day 1/task_1.py"`.

All LLM examples use the environment variable **`GROQ_API_KEY`**. Never commit `.env` or expose your key.

## Day-wise learning path

| Day | Deliverable | Concepts |
|---|---|---|
| 1 | Guarded maintenance assistant | Groq chat, prompt constraints, input guard |
| 2 | Conversational assistant | OpenAI-compatible Groq endpoint, history, sliding window |
| 3 | Prompt chain and evaluation | LangChain, templates, CSV benchmark |
| 4 | Ticket workflow | Pydantic validation, tools, CSV ticket storage |
| 5 | FAQ knowledge assistant | Chroma vector store, retrieval, LangGraph memory |
| 6 | Intent router | Pydantic structured output, conditional LangGraph routing |

## Demo and production notes

This is an educational prototype. Replace sample apartment FAQs, ticket storage, and support-hour rules with approved building data before real use. Add authentication, tenant isolation, audit logging, rate limits, privacy controls, monitoring, and human escalation before deployment. The emergency path is a reminder to contact local emergency services/building security; it is not an emergency-response service.
