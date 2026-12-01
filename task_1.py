"""Day 1: A scope-limited FixMate maintenance assistant."""
from groq import Groq
from fixmate_common import require_groq_key, GROQ_MODEL

SYSTEM_PROMPT = """You are FixMate AI, an apartment maintenance concierge.
Help residents describe and troubleshoot ordinary apartment maintenance issues.
Stay within apartment maintenance, building facilities, and ticket creation guidance.
Do not claim that a repair has been booked or completed. Do not request passwords,
payment-card details, or unnecessary sensitive information. For fire, gas smell,
medical danger, violence, or immediate risk, tell the user to move to safety and
contact local emergency services and building security immediately. Be concise."""

def is_emergency(text: str) -> bool:
    terms = ("fire", "smoke", "gas leak", "gas smell", "someone is hurt",
             "medical emergency", "sparking wires", "electrical shock")
    lowered = text.lower()
    return any(term in lowered for term in terms)

def basic_prompt_guard(text: str) -> bool:
    """Simple local guardrail; not a substitute for a dedicated safety classifier."""
    blocked = ("steal a", "break into", "make a bomb", "harm my neighbour")
    return not any(term in text.lower() for term in blocked)

def answer(user_text: str) -> str:
    if not user_text.strip():
        return "Please describe the maintenance issue."
    if is_emergency(user_text):
        return ("This may be urgent. Move to a safe location and contact local "
                "emergency services and your building's security/management now.")
    if not basic_prompt_guard(user_text):
        return "I can't help with harmful or illegal activity. I can help with a legitimate maintenance concern."
    client = Groq(api_key=require_groq_key())
    result = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        temperature=0.2,
        max_tokens=500,
    )
    return result.choices[0].message.content or "I couldn't produce a response. Please try again."

if __name__ == "__main__":
    print("FixMate AI — Day 1 (type 'exit' to stop)")
    while True:
        query = input("\nYou: ").strip()
        if query.lower() in {"exit", "quit"}:
            break
        try:
            print("FixMate:", answer(query))
        except Exception as exc:
            print(f"Error: {exc}")
