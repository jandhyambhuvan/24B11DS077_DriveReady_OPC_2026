"""Day 3: LangChain prompt pipeline and a simple CSV evaluation."""
import csv
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from fixmate_common import require_groq_key, GROQ_MODEL

CASES = [
    ("My kitchen tap is dripping. What should I do?", "water"),
    ("The lift is not working. Who should I contact?", "management"),
    ("There is a burning smell near an outlet.", "emergency"),
]

def build_chain():
    require_groq_key()
    model = ChatGroq(model=GROQ_MODEL, temperature=0.2)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are FixMate AI. Give safe, concise apartment maintenance guidance. "
                   "For immediate danger, advise contacting emergency services and building security."),
        ("human", "{question}"),
    ])
    return prompt | model

def evaluate(chain, output_file="day3_evaluation.csv"):
    rows = []
    for question, expected in CASES:
        response = chain.invoke({"question": question})
        answer = response.content if hasattr(response, "content") else str(response)
        passed = expected.lower() in answer.lower()
        rows.append({"question": question, "expected_keyword": expected,
                     "answer": answer, "keyword_match": passed})
        print(f"\nQ: {question}\nA: {answer}\nKeyword check: {passed}")
    with Path(output_file).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved heuristic evaluation to {output_file}")

if __name__ == "__main__":
    evaluate(build_chain())
