"""Day 2: Multi-turn FixMate chat using Groq's OpenAI-compatible endpoint."""
from openai import OpenAI
from fixmate_common import require_groq_key, GROQ_MODEL

BASE_URL = "https://api.groq.com/openai/v1"
SYSTEM = ("You are FixMate AI, an apartment maintenance concierge. "
          "Answer maintenance and building-facility questions. Never claim a ticket "
          "was submitted unless a ticket tool confirms it. For immediate danger, "
          "direct the resident to emergency services and building security.")
MAX_TURNS = 8

class FixMateChat:
    def __init__(self):
        self.client = OpenAI(api_key=require_groq_key(), base_url=BASE_URL)
        self.history = [{"role": "system", "content": SYSTEM}]

    def chat(self, message: str) -> str:
        if not message.strip():
            return "Please enter a message."
        urgent = ("fire", "gas leak", "gas smell", "medical emergency", "electrical shock")
        if any(word in message.lower() for word in urgent):
            return ("This may be an emergency. Move to safety and contact local "
                    "emergency services and building security immediately.")
        self.history.append({"role": "user", "content": message})
        # Keep the system prompt plus only the latest MAX_TURNS user/assistant turns.
        self.history = [self.history[0]] + self.history[1:][-MAX_TURNS * 2:]
        try:
            response = self.client.chat.completions.create(
                model=GROQ_MODEL,
                messages=self.history,
                temperature=0.25,
                max_tokens=600,
            )
            reply = response.choices[0].message.content or "Sorry, I have no response."
            self.history.append({"role": "assistant", "content": reply})
            return reply
        except Exception:
            # Remove the unanswered user turn so the history remains consistent.
            if self.history and self.history[-1]["role"] == "user":
                self.history.pop()
            raise

if __name__ == "__main__":
    bot = FixMateChat()
    print("FixMate AI — Day 2 (type 'exit' to stop)")
    while True:
        text = input("\nYou: ").strip()
        if text.lower() in {"exit", "quit"}:
            break
        try:
            print("FixMate:", bot.chat(text))
        except Exception as exc:
            print("Request failed:", exc)
