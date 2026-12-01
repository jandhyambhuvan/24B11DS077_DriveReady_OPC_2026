"""Day 6: Pydantic intent classification and conditional LangGraph routing."""
from typing import Literal, TypedDict
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, START, END
from fixmate_common import require_groq_key, GROQ_MODEL

class Intent(BaseModel):
    category: Literal["maintenance", "faq", "other", "emergency"] = Field(
        description="Best route for the resident's message"
    )
    reason: str = Field(description="Short explanation for the classification")

class State(TypedDict):
    message: str
    category: str
    reason: str
    response: str

def build_app():
    require_groq_key()
    model = ChatGroq(model=GROQ_MODEL, temperature=0).with_structured_output(Intent)
    classifier_prompt = ChatPromptTemplate.from_messages([
        ("system", "Classify the resident message. emergency means immediate danger "
                   "such as fire, gas leak, injury, violence, or electrical shock. "
                   "maintenance means a repair or fault. faq means a building-policy "
                   "or facilities question. other means unrelated or unclear."),
        ("human", "{message}"),
    ])
    classifier = classifier_prompt | model

    def classify(state: State):
        # Deterministic emergency pre-check takes precedence over model classification.
        urgent = ("fire", "smoke", "gas leak", "gas smell", "electrical shock",
                  "someone is injured", "medical emergency")
        if any(term in state["message"].lower() for term in urgent):
            return {"category": "emergency", "reason": "Matched an urgent safety phrase."}
        result = classifier.invoke({"message": state["message"]})
        return {"category": result.category, "reason": result.reason}

    def maintenance(state: State):
        return {"response": "I can help prepare a maintenance request. Describe the location, what happened, and when it began. For an official repair, contact building management or use the ticket workflow."}

    def faq(state: State):
        return {"response": "This looks like a building FAQ. Please check the approved resident handbook or ask management for the current policy; this demo does not yet connect the FAQ retriever."}

    def other(state: State):
        return {"response": "I can help with apartment maintenance and building facilities. Please rephrase your question in that context, or contact building management."}

    def emergency(state: State):
        return {"response": "This may be an emergency. Move to a safe location and contact local emergency services and building security immediately. Do not wait for this assistant."}

    graph = StateGraph(State)
    graph.add_node("classify", classify)
    graph.add_node("maintenance", maintenance)
    graph.add_node("faq", faq)
    graph.add_node("other", other)
    graph.add_node("emergency", emergency)
    graph.add_edge(START, "classify")
    graph.add_conditional_edges("classify", lambda s: s["category"], {
        "maintenance": "maintenance", "faq": "faq",
        "other": "other", "emergency": "emergency",
    })
    for node in ("maintenance", "faq", "other", "emergency"):
        graph.add_edge(node, END)
    return graph.compile()

if __name__ == "__main__":
    app = build_app()
    print("FixMate AI router — type 'exit' to stop")
    while True:
        message = input("\nYou: ").strip()
        if message.lower() in {"exit", "quit"}:
            break
        try:
            result = app.invoke({"message": message, "category": "", "reason": "", "response": ""})
            print(f"Route: {result['category']} ({result['reason']})")
            print("FixMate:", result["response"])
        except Exception as exc:
            print("Could not process request:", exc)
