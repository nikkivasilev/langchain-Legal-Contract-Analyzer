import json
from typing import Dict
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

CLAUSE_TYPES = ["Indemnity", "Termination", "Payment", "Confidentiality", "Liability", "Data Protection", "Governing Law", "Other"]
PROMPT = """ You are a contract analyst. Given the clause below, return a JSON object with these fields: - type: one of {types} - risk: one of ["Low","Medium","High"] - rationale: one short sentence explaining the risk - suggested_edit: one short suggested edit or negotiation point Clause: \"\"\"{clause}\"\"\" Return ONLY valid JSON. """.strip()
prompt = PromptTemplate(template=PROMPT, input_variables=["clause"], partial_variables={"types": ", ".join(CLAUSE_TYPES)})

# Use ChatOpenAI (or another model available to you)
llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
chain = prompt | llm


def analyze_clause(clause_text: str) -> Dict:
    resp = chain.invoke({"clause": clause_text})

    print(f"this is the resp {resp.content}")

    try:
        parsed = json.loads(resp.content)
    except Exception:
        import re
        m = re.search(r'\{.*\}', resp.content, re.S)
        if m:
            parsed = json.loads(m.group(0))

        else:
            parsed = {"type": "Other", "risk": "Medium", "rationale": "Could not parse LLM output", "suggested_edit": ""}

    return parsed