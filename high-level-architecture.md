# 🏗️ SYSTEM ARCHITECTURE (FROZEN)

## Project: **CareCompass (HC-2)**

---

## 1. Architectural Goals

This architecture is designed to:

* Be **feasible within hackathon constraints**
* Keep **AI behavior controlled and explainable**
* Enforce **non-diagnostic boundaries**
* Support both **chat-first and manual exploration**
* Be modular enough to scale conceptually

---

## 2. High-Level Architecture Overview

```
[ User Interface ]
        |
        v
[ Conversation Layer ]
        |
        v
[ Context & Intent Engine ]
        |
        +-------------------+
        |                   |
        v                   v
[ Care Pathway Engine ]   [ Cost Estimation Engine ]
        |                   |
        +---------+---------+
                  |
                  v
        [ Response Orchestration Layer ]
                  |
                  v
            [ UI Output Layer ]
```

Everything else is support logic. This is the spine.

---

## 3. Component Breakdown (Detailed)

### 3.1 User Interface Layer

**Purpose:** Interaction and transparency

**Components:**

* Chat interface (primary)
* Manual browsing interface (secondary)
* Cards for pathways, costs, options
* Disclaimers and boundary notices

**Responsibilities:**

* Collect user input (text-based)
* Display structured responses
* Allow user-controlled navigation
* Never hide uncertainty

**Key Rule:**
UI must always make it clear that the system provides *information*, not *medical advice*.

---

### 3.2 Conversation Layer (LLM Interface)

**Purpose:** Natural language understanding and response generation

**Responsibilities:**

* Interpret free-text input
* Ask clarifying, non-clinical questions
* Maintain consistent persona (Healthcare Navigator)
* Generate human-readable explanations

**Constraints:**

* Uses strict system prompt enforcing boundaries
* No diagnostic phrasing
* No authoritative language

**Important:**
This layer **does not decide content**. It only expresses it.

---

### 3.3 Context & Intent Engine

**Purpose:** Turn messy language into structured intent

**Inputs:**

* User messages
* Optional background context (location, insurance, budget)

**Outputs:**

* Care category (e.g., orthopedic, cardiology)
* User intent (exploration, cost planning, comparison)
* Constraints (urgency, affordability)

**Why this exists:**
To avoid “LLM magic answers” and show judges **structured reasoning**.

---

### 3.4 Care Pathway Engine

**Purpose:** Explain common healthcare journeys

**Data:**

* Predefined care pathway templates
* Step sequences (consultation → diagnostics → options)

**Responsibilities:**

* Provide descriptive, non-prescriptive flows
* Explain variability in pathways
* Highlight decision points

**Output Example:**

* “Patients often begin with…”
* “In some cases, doctors may suggest…”

**Hard Rule:**
Never recommend a specific treatment.

---

### 3.5 Cost Estimation Engine

**Purpose:** Transparency, not precision

**Data Sources:**

* Mocked datasets
* Public pricing references
* Rule-based cost ranges

**Responsibilities:**

* Provide indicative cost ranges
* Adjust by:

  * Location
  * Insurance status
  * Care type
* Explain why costs vary

**Output Format:**

* Ranges, not numbers
* Categories, not totals
* Contextual notes

---

### 3.6 Response Orchestration Layer

**Purpose:** Glue logic and safety control

**Responsibilities:**

* Combine outputs from:

  * Care Pathway Engine
  * Cost Estimation Engine
* Decide response structure
* Enforce disclaimers
* Choose when to ask follow-up questions

This layer ensures:

> AI never “freestyles” beyond allowed scope.

---

### 3.7 UI Output Layer

**Purpose:** Clarity and trust

**Outputs:**

* Summaries
* Pathway cards
* Cost breakdowns
* Question lists for doctors
* Next-step guidance

**Design Principle:**
Users should leave with **clarity**, not instructions.

---

## 4. Data Flow (Step-by-Step)

1. User enters natural language input
2. Conversation Layer parses language
3. Context Engine extracts intent & constraints
4. Care Pathway Engine generates pathway
5. Cost Engine generates ranges
6. Orchestration Layer merges safely
7. UI presents structured, transparent output

No shortcuts. No hidden logic.

---

## 5. AI Governance & Safety Controls

### System Prompt Rules

* Never diagnose
* Never recommend treatment
* Always use neutral phrasing
* Always include uncertainty language
* Always encourage professional consultation

### Fallback Handling

If user asks:

* “What should I do?”
* “What disease is this?”
* “Which treatment is best?”

System responds with:

* Boundary explanation
* Redirection to informational guidance

---

## 6. Memory & Personalization Architecture

### Session-Based Memory

* Stored in Context Engine
* Cleared by default

### Optional Profile Layer (Conceptual)

* User-controlled
* Preference-based only
* No medical records

---

## 7. What This Architecture Explicitly Avoids

* No real-time hospital booking
* No doctor ranking algorithms
* No medical inference models
* No continuous health monitoring
* No regulatory claims

These are **deliberate omissions**, not missing features.

---

## 8. Scalability (Conceptual, Not Implemented)

The architecture allows:

* Adding more care pathways
* Expanding cost datasets
* Localization by geography
* Integration with external directories (future)

But **none of this is required for the hackathon demo**.

---

## 9. Architecture Freeze Statement

This architecture is **final and frozen**.

Any future feature must:

* Fit within an existing component
* Respect system boundaries
* Not introduce clinical decision-making

If it doesn’t fit, it doesn’t get built.

---
