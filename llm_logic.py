def build_prompt(user_question, scenario, regulatory_text):
    """
    WHY:
    LLM ko clearly batana padta hai:
    - kaunsa rule use kare
    - kaunsa format follow kare
    """

    prompt = f"""
You are a regulatory reporting assistant.

Use ONLY the regulatory text below.
Generate output strictly in JSON format.

Schema:
{{
  "template": "COREP C 01.00",
  "Issued_Share_Capital": number,
  "Retained_Earnings": number,
  "CET1_Capital": number
}}

Regulatory Text:
{regulatory_text}

User Question:
{user_question}

Scenario:
{scenario}

Rule:
CET1 = Issued Share Capital + Retained Earnings
"""
    return prompt


# MOCK RESPONSE (kyunki prototype hai)
def mock_llm_response():
    return {
        "template": "COREP C 01.00",
        "Issued_Share_Capital": 100000000,
        "Retained_Earnings": 40000000,
        "CET1_Capital": 140000000
    }
