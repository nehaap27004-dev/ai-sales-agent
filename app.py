"""
AI Sales Agent Backend (Mini Project)
----------------------------------
Implements a basic AI-powered sales agent with:
- Chat API (/chat)
- Intent detection (hybrid rule-based + LLM-ready)
- Conversation memory (in-memory)
- AI-style response generation (prompt-driven, pluggable)
- Lead scoring & next-best-action suggestion

Run:
  pip install fastapi uvicorn pydantic
  uvicorn app:app --reload

Test:
  POST http://127.0.0.1:8000/chat
"""

from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, List
import re

app = FastAPI(title="AI Sales Agent")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# In-memory storage
# -----------------------------
conversation_memory: Dict[str, List[Dict[str, str]]] = {}

# -----------------------------
# Models
# -----------------------------
class ChatRequest(BaseModel):
    lead_id: str
    message: str

class ChatResponse(BaseModel):
    reply: str
    intent: str
    confidence: float
    next_action: str
    lead_score: int
    lead_status: str

# -----------------------------
# Intent Detection (Rule-based)
# -----------------------------
INTENTS = {
    "pricing_inquiry": [r"price", r"pricing", r"cost", r"plan"],
    "demo_request": [r"demo", r"trial", r"walkthrough"],
    "feature_inquiry": [r"feature", r"capabilit", r"integration"],
    "follow_up": [r"call", r"contact", r"follow up"],
    "not_interested": [r"not interested", r"no thanks", r"stop"]
}

def detect_intent(message: str):
    msg = message.lower()
    for intent, patterns in INTENTS.items():
        for p in patterns:
            if re.search(p, msg):
                return intent, 0.85
    return "general_inquiry", 0.6

# -----------------------------
# AI-style Response Generator
# (LLM-ready prompt logic)
# -----------------------------
SYSTEM_PROMPT = (
    "You are a polite, concise, goal-oriented AI sales assistant. "
    "Your objective is to help users understand the product and move them closer to a demo or follow-up call."
)

def generate_reply(intent: str):
    if intent == "pricing_inquiry":
        return "Our pricing starts from ₹999 per month. Would you like to schedule a demo?", "offer_demo"
    if intent == "demo_request":
        return "Great choice! I can help you book a demo. What time works best for you?", "schedule_demo"
    if intent == "feature_inquiry":
        return "Our product includes automation, analytics, and CRM integrations. Would you like a demo to explore these features?", "offer_demo"
    if intent == "follow_up":
        return "Sure, a sales representative can contact you shortly. May I know your preferred time?", "assign_sales_rep"
    if intent == "not_interested":
        return "No problem at all. If you change your mind, feel free to reach out anytime.", "close_lead"
    return "I’d be happy to help. Could you please tell me what you’d like to know about our product?", "ask_clarifying_question"

# -----------------------------
# Lead Scoring
# -----------------------------
INTENT_SCORE = {
    "pricing_inquiry": 25,
    "demo_request": 35,
    "feature_inquiry": 20,
    "follow_up": 30,
    "not_interested": -20,
    "general_inquiry": 10
}

def calculate_lead_score(lead_id: str, intent: str):
    messages = conversation_memory.get(lead_id, [])
    base = min(len(messages) * 5, 30)
    intent_score = INTENT_SCORE.get(intent, 0)
    score = max(0, min(100, base + intent_score + 20))

    if score >= 70:
        status = "hot"
    elif score >= 40:
        status = "warm"
    else:
        status = "cold"

    return score, status

# -----------------------------
# Chat API
# -----------------------------
@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    # store conversation
    conversation_memory.setdefault(req.lead_id, []).append({
        "role": "user",
        "content": req.message
    })

    # keep last 5 messages
    conversation_memory[req.lead_id] = conversation_memory[req.lead_id][-5:]

    # intent detection
    intent, confidence = detect_intent(req.message)

    # generate reply
    reply, next_action = generate_reply(intent)

    conversation_memory[req.lead_id].append({
        "role": "assistant",
        "content": reply
    })

    # lead scoring
    lead_score, lead_status = calculate_lead_score(req.lead_id, intent)

    return ChatResponse(
        reply=reply,
        intent=intent,
        confidence=confidence,
        next_action=next_action,
        lead_score=lead_score,
        lead_status=lead_status
    )
