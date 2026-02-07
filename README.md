# LLM-assisted COREP Reporting Assistant (Prototype)

## Overview
UK banks regulated under the PRA Rulebook are required to submit COREP
(Common Reporting) regulatory returns. Preparing these returns is complex,
time-consuming, and error-prone due to dense regulatory text and detailed
template instructions.

This project is a **prototype of an LLM-assisted regulatory reporting
assistant** that demonstrates how large language models can support analysts
in interpreting regulatory rules and mapping them into COREP reporting
templates.

The prototype focuses on a **narrow, well-defined subset of COREP**:
**Own Funds reporting (COREP Template C 01.00)**.

---

## Problem Statement
Analysts must:
- Interpret PRA Rulebook and EBA COREP instructions
- Translate regulatory guidance into structured COREP fields
- Ensure internal consistency and auditability

This prototype demonstrates an end-to-end workflow:
**user query → regulatory text retrieval → structured LLM output → COREP
template extract → validation → audit log**.

---

## Scope and Assumptions
- Scope limited to **COREP C 01.00 (Own Funds – CET1 capital)**
- Regulatory text is ingested manually for the prototype
- LLM response is mocked to focus on reporting logic and traceability
- The UI is illustrative and not production-grade

---

## Architecture and Flow

1. User enters a natural-language reporting question and scenario
2. Relevant PRA and COREP regulatory text is provided to the LLM
3. The LLM generates **schema-aligned structured output (JSON)**
4. Output is mapped to a simplified COREP template extract
5. Basic validation rules are applied
6. An audit log links populated fields to regulatory references

---

## Project Structure

corep-assistant/
│
├── data/
│ └── regulatory_text.txt # PRA Rulebook + COREP instructions
│
├── app.py # Streamlit UI
├── llm_logic.py # LLM prompt and response logic
├── validator.py # Validation rules
├── utils.py # COREP table + audit log
├── requirements.txt
└── README.md


---

## Key Features

- **Natural-language interface** for regulatory questions
- **Structured LLM output** aligned to COREP schema
- **Human-readable COREP template extract**
- **Basic validation checks** for consistency
- **Audit log** for regulatory traceability

---

## Technologies Used

- Python
- Streamlit (UI)
- Large Language Model (conceptual / mocked)
- JSON-based schema validation

---

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
Run the application:

streamlit run app.py


Open the local Streamlit URL in your browser.
Success Criteria Alignment

This prototype demonstrates:
End-to-end regulatory reporting workflow
Retrieval and use of regulatory text
Structured, schema-aligned LLM output
COREP template population
Validation and auditability

Future Enhancements
Support for additional COREP templates
Automated regulatory text retrieval
Real LLM API integration
More advanced validation rules

## How to Run the Application
```bash
pip install -r requirements.txt
streamlit run app.py