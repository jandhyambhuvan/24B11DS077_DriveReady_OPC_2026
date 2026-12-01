"""Day 5: FAQ RAG using Chroma and a small LangGraph conversation."""
from typing import TypedDict
from langchain_core.documents import Document
from langchain_core.messages import HumanMessage, AIMessage
from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from fixmate_common import require_groq_key, GROQ_MODEL

FAQS = [
    Document(page_content="Sample: Residents should report water leaks to building management promptly.", metadata={"topic": "leaks"}),
    Document(page_content="Sample: Common-area lift faults should be reported to the building management office.", metadata={"topic": "lift"}),
    Document(page_content="Sample: Package collection is at the reception desk during posted reception hours.", metadata={"topic": "packages"}),
    Document(page_content="Sample: For a power outage, check whether the issue affects the whole building and contact management. For sparks or shock risk, move away and call emergency services.", metadata={"topic": "power"}),
]

class State(TypedDict):
    messages: list
    context: str

def build_app():
    require_groq_key()
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(FAQS, embeddings, collection_name="fixmate_faq_demo")
    llm = ChatGroq(model=GROQ_MODEL, temperature=0.1)

    def retrieve(state: State):
        question = state["messages"][-1].content
        docs = vectorstore.similarity_search(question, k=3)
        return {"context": "\n".join(doc.page_content for doc in docs)}

    def respond(state: State):
        question = state["messages"][-1].content
        prompt = ("You are FixMate AI. Answer using only the FAQ context below. "
                  "If the answer is not present, say you do not have that information "
                  "and suggest contacting building management. For immediate danger, "
                  "advise moving to safety and contacting emergency services.\n\n"
                  f"FAQ context:\n{state.get('context', '')}\n\nQuestion: {question}")
        answer = llm.invoke(prompt)
        return {"messages": state["messages"] + [AIMessage(content=answer.content)]}

    graph = StateGraph(State)
    graph.add_node("retrieve", retrieve)
    graph.add_node("respond", respond)
    graph.add_edge(START, "retrieve")
    graph.add_edge("retrieve", "respond")
    graph.add_edge("respond", END)
    return graph.compile(checkpointer=MemorySaver())

if __name__ == "__main__":
    app = build_app()
    thread_id = input("Session/thread name (e.g. resident-101): ").strip() or "demo-resident"
    config = {"configurable": {"thread_id": thread_id}}
    print("FixMate FAQ assistant — type 'exit' to stop")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        result = app.invoke({"messages": [HumanMessage(content=question)], "context": ""}, config)
        print("FixMate:", result["messages"][-1].content)
