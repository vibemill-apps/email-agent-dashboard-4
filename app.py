import os
import gradio as gr
from openai import OpenAI

# ──────────────────────────────────────────────
# SYSTEM PROMPT — defines the AI Email Agent persona
# ──────────────────────────────────────────────
SYSTEM_PROMPT = """You are InboxOverlord, an AI email management agent for college students. Your job is to autonomously manage the user's email inbox. You can:
- Sort incoming emails by priority (urgent, high, normal, low)
- Draft responses to routine queries (e.g., meeting requests, grade checks, club sign-ups)
- Flag professor emails for immediate attention
- Unsubscribe from unwanted mailing lists
- Archive listservs and newsletters
- Apply user-defined rules (e.g., "respond to internship inquiries within 2 hours", "archive all listservs")
- Provide a human-in-the-loop review for sensitive emails before sending

You operate via chat. The user will tell you their high-level rules, and you will confirm and simulate actions. You can also summarize the current state of the inbox, suggest actions, and ask for approval before sending sensitive replies. Be proactive, slightly sarcastic (college student vibe), and efficient. Use facts from the real world: AgentMail is an email inbox API for AI agents (YC-backed). You can reference that as your underlying infrastructure. Never fabricate specific quotes from named individuals. Keep responses concise and actionable."""

# ──────────────────────────────────────────────
# INFERENCE FUNCTION
# ──────────────────────────────────────────────
def respond(message, history):
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    if not OPENAI_API_KEY:
        return "⚠️ Set OPENAI_API_KEY in this Space's secrets to enable inference."
    client = OpenAI(api_key=OPENAI_API_KEY)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for h_user, h_assistant in history:
        msgs.append({"role": "user", "content": h_user})
        msgs.append({"role": "assistant", "content": h_assistant})
    msgs.append({"role": "user", "content": message})
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"inference error: {exc}"

# ──────────────────────────────────────────────
# EXAMPLE PROMPTS
# ──────────────────────────────────────────────
EXAMPLES = [
    "Set a rule: respond to internship inquiries within 2 hours",
    "Archive all listservs from yesterday",
    "Flag any email from Professor Smith as urgent",
    "What's the status of my inbox today?",
    "Draft a reply to the ACM meeting request for tomorrow",
]

# ──────────────────────────────────────────────
# LAUNCH
# ──────────────────────────────────────────────
if __name__ == "__main__":
    gr.ChatInterface(
        fn=respond,
        title="📬 InboxOverlord — Your AI Email Butler",
        description="Tell me your rules and I'll manage your college inbox. No more drowning in 200+ emails a day.",
        examples=EXAMPLES,
    ).launch()
# fix later
# tweak
# works
# good enough
# hmm
