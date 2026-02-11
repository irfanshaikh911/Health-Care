# 📌 SOURCE OF TRUTH DOCUMENT

## Project Code: **HC-2**

## Project Name (Working): **CareCompass**

---

## 1. Project Summary

CareCompass is a **chat-first, patient-centric healthcare navigation system** designed to help individuals understand care pathways, treatment options, and indicative costs before engaging with healthcare providers.

The system enables users to express their concerns in plain language and receive structured, neutral, and transparent information about what typically happens next in a healthcare journey. It focuses on **clarity, preparedness, and cost awareness**, without providing medical diagnosis or treatment advice.

CareCompass acts as an **information and decision-support layer**, not a clinical system.

---

## 2. Problem Statement

Healthcare systems are complex, opaque, and intimidating for patients.

Common patient challenges include:

* Lack of understanding of medical terminology
* Uncertainty about next steps after symptoms or doctor consultations
* No visibility into treatment pathways
* Poor or no upfront cost transparency
* Inability to ask informed questions during consultations

As a result, patients often:

* Delay care
* Agree to procedures they don’t fully understand
* Face unexpected financial burdens
* Feel disempowered during medical decisions

There is a need for a **patient-side navigation tool** that explains healthcare journeys in simple terms and improves decision preparedness without attempting to replace medical professionals.

---

## 3. Objectives

### Primary Objectives

* Reduce patient confusion during early healthcare decision-making
* Improve awareness of care pathways and available options
* Provide indicative cost transparency before treatment decisions
* Empower patients to ask better questions during consultations

### Secondary Objectives

* Lower anxiety caused by uncertainty
* Improve patient-provider communication quality
* Enable informed financial planning for healthcare

---

## 4. Target Users

* First-time patients
* Individuals navigating unfamiliar treatments
* Patients without medical literacy
* Cost-sensitive users
* Users planning non-emergency or elective care

### Explicitly Not Targeting

* Emergency medical situations
* Critical or life-threatening conditions requiring immediate care
* Clinical professionals seeking diagnostic tools

---

## 5. Scope Definition (Critical Section)

### 5.1 What the System **DOES**

* Accepts free-text user input describing concerns or situations
* Asks non-clinical clarifying questions (location, insurance, urgency)
* Structures user input into a **care context**
* Explains **commonly followed care pathways**
* Displays **indicative cost ranges**
* Highlights trade-offs (time, cost, invasiveness)
* Generates suggested questions for doctor consultations
* Allows manual exploration alongside chat-based guidance

---

### 5.2 What the System **DOES NOT** Do (Non-Negotiable)

* Does NOT diagnose medical conditions
* Does NOT recommend specific treatments
* Does NOT suggest medications
* Does NOT predict outcomes or recovery
* Does NOT replace medical professionals
* Does NOT rank doctors or hospitals by “quality”
* Does NOT store or process medical records

This boundary must be stated verbally and visually in demos and presentations.

---

## 6. Core Design Principles

1. **Information over Instruction**
   The system explains options, not decisions.

2. **Transparency over Certainty**
   Uncertainty and variability are explicitly acknowledged.

3. **User Control**
   Users can explore manually and override chat suggestions.

4. **Ethical Restraint**
   The system avoids medical authority or prescriptive language.

5. **Minimal Input, Maximum Clarity**
   Users should not need medical knowledge to benefit.

---

## 7. User Journey (Canonical Flow)

### Step 1: Entry

* User opens app
* Sees disclaimer and purpose
* Chooses chat or manual browsing

### Step 2: Conversational Discovery

* User describes concern in natural language
* System extracts intent and concern type
* System asks contextual clarifying questions

### Step 3: Context Enrichment (Optional)

* User may share:

  * Age range
  * Insurance type
  * Location
  * Budget sensitivity
* Framed as preference/context, not medical data

### Step 4: Care Pathway Explanation

* System explains common steps patients often experience
* Uses neutral, descriptive language

### Step 5: Cost Transparency

* Displays cost ranges by category
* Explains variation factors
* Distinguishes insured vs non-insured scenarios

### Step 6: Option Comparison

* Shows alternative care paths
* Highlights trade-offs clearly

### Step 7: Question Builder

* Generates consultation questions
* Helps users prepare for doctor visits

### Step 8: Exit & Summary

* Summarizes insights
* Lists next actions
* Encourages professional consultation

---

## 8. Role of AI (LLM)

### AI Responsibilities

* Interpret unstructured user input
* Extract intent and constraints
* Generate neutral explanations
* Adapt information to user context
* Maintain consistent persona and tone

### AI Limitations

* No clinical reasoning
* No diagnosis or prediction
* No authoritative recommendations

### AI Persona

* Healthcare Navigator
* Informational, calm, neutral
* Supportive but non-authoritative

---

## 9. Personalization & Memory

### Allowed Personalization

* Location
* Insurance status
* Budget sensitivity
* Interaction preferences

### Memory Scope

* Session-based by default
* Optional user-controlled profiles
* Clear reset/delete options

### Not Stored

* Diagnoses
* Medical records
* Sensitive health data beyond session context

---

## 10. Data Strategy (Hackathon Context)

### Data Sources

* Mocked or publicly available cost data
* Simulated care pathways
* Synthetic examples for demonstration

### Transparency

* All data shown as indicative
* Assumptions clearly stated

---

## 11. Evaluation Metrics (Conceptual)

* Reduction in user confusion (self-reported clarity)
* Ability to articulate next steps
* Quality of generated consultation questions
* User confidence in decision-making

---

## 12. Risks & Mitigations

| Risk                                | Mitigation                             |
| ----------------------------------- | -------------------------------------- |
| Misinterpretation as medical advice | Clear disclaimers, language discipline |
| Overtrust in AI                     | Hybrid UI, transparency                |
| Data inaccuracies                   | Ranges, assumptions stated             |
| Scope creep                         | Locked boundaries section              |

---

## 13. Success Criteria (Hackathon)

* Clear demo flow end-to-end
* Judges understand purpose in under 60 seconds
* No ethical red flags during Q&A
* Strong narrative of empowerment and clarity

---

## 14. Final Statement

CareCompass is designed to make healthcare **legible, not automatic**.
It does not tell patients what to do.
It helps them understand what is happening, what options exist, and what questions matter.

This document represents the **final frozen scope** of the project.
Any future changes must respect the boundaries defined above.

---

This is now your **single source of truth**.
