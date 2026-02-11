# 🔧 FINAL TECHNICAL IMPLEMENTATION DOCUMENT

## Project: **CareCompass (HC-2)**

**Status:** Architecture & Implementation Frozen

---

## 1. Technology Stack (Final)

### Frontend

* **Framework:** React
* **Purpose:** User interaction, visualization, transparency
* **Responsibilities:** Input capture, structured display, disclaimers

### Backend

* **Language:** Python
* **Framework:** FastAPI
* **Purpose:** Orchestration, safety enforcement, logic execution

### AI / LLM

* **LLM Runtime:** Ollama (local)
* **Model:** Any Ollama-supported open model (e.g., LLaMA, Mistral)
* **Framework:** LangChain
* **Purpose:** Language generation only (not logic)

### Data

* **Format:** Static JSON
* **Type:** Mocked / synthetic / public reference
* **Scope:** Care pathways, cost ranges

### Key Constraint

* **100% open-source**
* **No cloud dependency**
* **No proprietary APIs**

---

## 2. System Architecture (Implemented View)

```
React Frontend
      |
      | REST (JSON)
      v
FastAPI Backend
      |
      +--> Intent & Context Engine
      |
      +--> Care Pathway Engine
      |
      +--> Cost Estimation Engine
      |
      +--> Safety & Boundary Layer
      |
      +--> LangChain (LLM via Ollama)
      |
      v
Structured Response → Frontend
```

**Critical design rule:**
The LLM never decides *what* to say, only *how* to say it.

---

## 3. Backend Implementation (FastAPI)

### 3.1 Directory Structure (Frozen)

```text
backend/
├── app/
│   ├── main.py
│   ├── api/
│   │   └── chat.py
│   ├── core/
│   │   ├── orchestrator.py
│   │   ├── intent_parser.py
│   │   ├── llm_service.py
│   │   └── safety.py
│   ├── services/
│   │   ├── care_pathways.py
│   │   └── cost_engine.py
│   ├── data/
│   │   ├── pathways.json
│   │   └── cost_ranges.json
│   └── models/
│       └── schemas.py
└── requirements.txt
```

No extra layers. No “helpers” folder sprawl. This is enough.

---

### 3.2 API Layer

#### Endpoint: `POST /chat`

**Purpose:**
Single entry point for all user interactions.

**Request Schema**

```json
{
  "message": "Doctor mentioned knee surgery",
  "session_context": {
    "location": "Pune",
    "insurance": "private",
    "budget_sensitivity": "medium"
  }
}
```

**Response Schema**

```json
{
  "summary": "Here is an overview of how patients typically explore care options...",
  "care_pathway": [
    "Initial consultation",
    "Imaging diagnostics",
    "Non-surgical management",
    "Surgical discussion (if applicable)"
  ],
  "costs": {
    "consultation": "₹500 – ₹1,500",
    "diagnostics": "₹2,000 – ₹6,000",
    "therapy": "₹1,000 – ₹3,000 per session"
  },
  "questions_to_ask": [
    "What non-surgical options are available?",
    "What costs are not covered by insurance?",
    "What is the recovery timeline?"
  ],
  "disclaimer": "This information is for awareness only and does not replace professional medical advice."
}
```

This is the **only contract** the frontend relies on.

---

## 4. Core Logic Components

---

### 4.1 Intent & Context Engine

**File:** `intent_parser.py`

**Purpose:**
Convert unstructured user language into structured intent.

**Responsibilities**

* Identify care category (e.g., orthopedic)
* Identify user intent:

  * Exploration
  * Cost planning
  * Option comparison
* Extract constraints:

  * Location
  * Insurance
  * Budget sensitivity

**Implementation Approach**

* Keyword-based rules
* Simple pattern matching
* Deterministic and explainable

**Output Example**

```python
{
  "care_category": "orthopedic",
  "intent": "cost_exploration",
  "constraints": {
    "location": "Pune",
    "insurance": "private",
    "budget": "medium"
  }
}
```

This structure is **explicitly shown to judges** when explaining system logic.

---

### 4.2 Care Pathway Engine

**Files:** `care_pathways.py`, `pathways.json`

**Purpose:**
Explain *common* healthcare journeys descriptively.

**Data Format (`pathways.json`)**

```json
{
  "orthopedic": {
    "steps": [
      "Initial consultation",
      "Imaging diagnostics",
      "Non-surgical management",
      "Surgical discussion (if required)"
    ],
    "notes": "Actual pathways depend on clinical evaluation."
  }
}
```

**Rules**

* No recommendations
* No prioritization
* No “best option”

Language must always be:

* “Patients often…”
* “Doctors may consider…”

Never:

* “You should”
* “This is the best treatment”

---

### 4.3 Cost Estimation Engine

**Files:** `cost_engine.py`, `cost_ranges.json`

**Purpose:**
Provide **indicative cost transparency**, not precision.

**Data Format (`cost_ranges.json`)**

```json
{
  "orthopedic": {
    "consultation": [500, 1500],
    "diagnostics": [2000, 6000],
    "therapy": [1000, 3000]
  }
}
```

**Logic**

* Select base range
* Apply simple modifiers:

  * Location tier
  * Insurance coverage
* Return ranges as strings

**Rules**

* No totals
* No predictions
* No guarantees

Everything is clearly labeled “indicative”.

---

### 4.4 Safety & Boundary Layer

**File:** `safety.py`

**Purpose:**
Prevent medical overreach.

**Detects**

* Diagnosis requests
* Treatment recommendations
* Prescriptive language triggers

**Handling Strategy**

* Acknowledge user concern
* Clearly state boundary
* Redirect to informational guidance

This layer **overrides all others** if triggered.

---

### 4.5 LLM Integration Layer

**File:** `llm_service.py`

**Tools**

* LangChain
* Ollama (local)

**LLM Role**

* Phrase structured content
* Maintain persona
* Improve readability
* Ask neutral clarifying questions

**LLM Restrictions**

* No diagnosis
* No treatment advice
* No decision-making

**System Prompt Includes**

* Persona: Healthcare Navigator
* Explicit prohibitions
* Mandatory disclaimer phrasing
* Neutral language requirements

The LLM is a **language renderer**, not a brain.

---

### 4.6 Orchestration Layer

**File:** `orchestrator.py`

**Purpose:**
Central control of all logic and safety.

**Flow**

1. Receive user message
2. Run intent parser
3. Fetch care pathway
4. Fetch cost ranges
5. Apply safety checks
6. Send structured content to LLM
7. Assemble final response object

If judges ask:

> “Where do you prevent unsafe outputs?”

You point here.

---

## 5. Frontend Implementation (React)

### 5.1 Core Components

* `ChatWindow.jsx`
* `MessageBubble.jsx`
* `PathwayCards.jsx`
* `CostCards.jsx`
* `QuestionList.jsx`
* `DisclaimerBanner.jsx`

### 5.2 UI Rules

* Disclaimers always visible
* Multiple options always shown
* No “recommended” badges
* Manual exploration always available

The UI reinforces **ethical restraint visually**, not just textually.

---

## 6. Session & Memory Handling

* Session-based context only
* Stored in backend memory
* Cleared on refresh
* Optional profile concept (not implemented)

No medical records. No persistence of sensitive data.

---

## 7. Hackathon Scope Lock (Non-Negotiable)

You will implement:

* One care category
* One complete user journey
* Mocked datasets
* Local Ollama model

You will NOT implement:

* User accounts
* Real hospital listings
* Symptom checking
* Diagnosis logic
* Doctor ranking

This is intentional restraint, not missing work.

---

## 8. Demo Readiness

This implementation supports:

* A clean end-to-end demo
* Clear explanation of AI role
* Strong ethical positioning
* Predictable behavior under questioning

Which is exactly what judges reward, whether they admit it or not.

---

## 9. Final Freeze Statement

This document represents the **final, authoritative technical implementation** for CareCompass (HC-2).

* Architecture is frozen
* Scope is frozen
* Responsibilities are frozen

Any feature not described here is **out of scope**.

---