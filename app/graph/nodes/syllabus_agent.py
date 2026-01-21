from app.graph.state import AgentState
from app.graph.nodes.llm import call_llm
import json

def syllabus_agent(state: AgentState) -> AgentState:
    if not state.get("syllabus_raw"):
        state["final_response"] = "No syllabus provided to break down."
        return state

    prompt = f"""
Return ONLY valid JSON.
No explanations.
No markdown.
No backticks.

JSON schema:
[
  {{
    "unit": "string",
    "topics": ["string"],
    "effort": "low | medium | high"
  }}
]

Syllabus:
{state['syllabus_raw']}
"""

    response = call_llm(prompt).strip()

    try:
        start = response.find("[")
        end = response.rfind("]") + 1
        state["syllabus_breakdown"] = json.loads(response[start:end])
        state["final_response"] = "Syllabus successfully broken down."
    except Exception:
        state["syllabus_breakdown"] = []
        state["final_response"] = "Failed to parse syllabus."

    return state
