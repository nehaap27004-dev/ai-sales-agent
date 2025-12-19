# AI Sales Agent – Full Stack Mini Project

## Overview

This project implements a **basic AI-powered Sales Agent** that can chat with potential customers, detect their intent, maintain conversation context, and suggest next-best actions for a sales representative.

It is built as a **full-stack application** with:

* **Backend:** FastAPI (Python)
* **Frontend:** HTML + CSS + JavaScript
* **AI Logic:** Rule-based intent detection (LLM-ready design)

The system is designed to be simple, explainable, and extensible, aligning with real-world sales automation workflows.

---

## Architecture

```
Frontend (HTML + JS)
        |
        |  HTTP POST /chat
        v
FastAPI Backend
  ├── Intent Detection
  ├── AI-style Response Generation
  ├── Conversation Memory
  ├── Lead Scoring
  └── Next Best Action Suggestion
```

### Key Components

#### 1. Chat API (`POST /chat`)

* Accepts user messages per `lead_id`
* Returns AI response, detected intent, confidence score, lead score, and next action

#### 2. Conversation Memory

* Stores last **5 messages per lead**
* Implemented using in-memory storage (dictionary)
* Easily replaceable with a database (SQLite/Postgres)

#### 3. Intent Detection

* Implemented using **rule-based NLP (regex matching)**
* Detects the following intents:

  * Pricing inquiry
  * Demo request
  * Feature inquiry
  * Follow-up / call request
  * Not interested
  * General inquiry (fallback)

**Design choice:**
Rule-based detection was chosen for simplicity, transparency, and speed. The design is LLM-ready and can be upgraded to GPT/LLaMA-based classification without architectural changes.

#### 4. AI Response Generation

* Responses are mapped to detected intents
* Uses a **system prompt concept** to enforce:

  * Polite tone
  * Concise responses
  * Sales-oriented goal (demo or follow-up)

#### 5. Lead Scoring

* Score range: **0–100**
* Factors:

  * Number of messages (engagement)
  * Detected intent weight

Lead Status:

* **Hot:** ≥ 70
* **Warm:** 40–69
* **Cold:** < 40

---

## AI / LLM Usage & Prompt Strategy

### Current Implementation

* Rule-based intent detection
* AI-style response templates
* Deterministic and explainable behavior

### LLM-Ready Design

The system is designed to easily integrate an LLM:

* Replace `detect_intent()` with GPT-based classification
* Replace response templates with LLM-generated replies
* Use last 3–5 messages as prompt context

Example system prompt (conceptual):

```
You are a polite, concise, and goal-oriented AI sales assistant.
Your goal is to help users understand the product and guide them toward a demo or follow-up call.
```

---

## How to Run Locally

### 1. Backend Setup

#### Install dependencies

```bash
pip install fastapi uvicorn pydantic
```

#### Start the server

```bash
python -m uvicorn app:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

### 2. Frontend Setup

* Open `index.html` using:

  * Right-click → **Open with browser**
  * OR VS Code **Live Server** extension

The frontend sends requests to:

```
http://127.0.0.1:8000/chat
```

> CORS is enabled in FastAPI to allow frontend-backend communication.

---

## Sample API Request & Response

### Request

```json
POST /chat
{
  "lead_id": "123",
  "message": "I want to know the pricing"
}
```

### Response

```json
{
  "reply": "Our pricing starts from ₹999 per month. Would you like to schedule a demo?",
  "intent": "pricing_inquiry",
  "confidence": 0.85,
  "next_action": "offer_demo",
  "lead_score": 72,
  "lead_status": "hot"
}
```

---

## Design Decisions Summary

* **FastAPI** for clean API design and speed
* **Rule-based intent detection** for explainability
* **Decoupled frontend and backend** for modularity
* **In-memory storage** for simplicity (easy DB upgrade)
* **LLM-ready architecture** without vendor lock-in

---

## Optional Enhancements (Future Work)

* OpenAI / Azure OpenAI integration
* CRM or calendar tool-calling
* Email follow-up draft generation
* Persistent database storage
* Multi-language support
* React-based frontend

---

## Author

**AI Developer Intern Evaluation Task**

This project demonstrates full-stack development, AI logic design, and practical problem-solving aligned with real-world sales automation systems.
