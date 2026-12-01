# Day 3 — Prompt Chain and Evaluation

## Objective
Move the assistant into a reusable LangChain prompt pipeline and measure answer quality against a small test set.

## Tasks
1. Create a `ChatGroq` model and a `ChatPromptTemplate`.
2. Build a chain with `prompt | model`.
3. Add a small CSV benchmark containing questions and expected topic keywords.
4. Run the benchmark and report whether each answer contains its expected keyword.
5. Optionally inspect the simple agent/tool integration preview.

## Run
`python "Day 3/task_3.py"` (from the project root).

## Acceptance checklist
- [ ] Prompt and model are separate reusable components.
- [ ] Benchmark cases are data-driven.
- [ ] Results are printed and saved to `day3_evaluation.csv`.
- [ ] Evaluation is described as a lightweight heuristic, not a full quality metric.
