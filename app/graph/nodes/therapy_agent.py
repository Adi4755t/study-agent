from app.graph.state import AgentState
from app.graph.nodes.llm import call_llm

def therapy_agent(state: AgentState) -> AgentState:
    prompt = """
You are a calm, grounded study mentor.
The student feels stressed and overwhelmed.

Respond with:
- emotional reassurance
- practical grounding advice
- realistic encouragement
- no clichés
"""

    reply = call_llm(prompt)
    state["final_response"] = reply
    return state
