from app.graph.state import AgentState
from app.graph.nodes.llm import call_llm

def commitment_agent(state: AgentState) -> AgentState:
    text = f"""
User input:
{state.get("user_input")}

Study plan:
{state.get("study_plan")}
"""

    prompt = f"""
You are a commitment risk analyzer for students.

Detect unrealistic or risky commitments such as:
- extremely long study hours
- no breaks
- very short timelines
- unhealthy promises

Return STRICT JSON only in this format:
{{
  "risk": "LOW | MEDIUM | HIGH",
  "reason": "short explanation"
}}

{text}
"""

    response = call_llm(prompt).strip()

    try:
        import json
        data = json.loads(response)
        state["commitment_risk"] = data.get("risk", "LOW")
        state["commitment_reason"] = data.get("reason", "")
    except Exception:
        state["commitment_risk"] = "LOW"
        state["commitment_reason"] = ""

    return state
