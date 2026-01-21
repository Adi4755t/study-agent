from app.graph.state import AgentState
from app.graph.nodes.llm import call_llm

def rewrite_agent(state: AgentState) -> AgentState:
    prompt = f"""
The following study plan is unrealistic or unhealthy.

Rewrite it to be more realistic, balanced, and achievable.
Keep breaks and reasonable daily workload.

Original plan:
{state["study_plan"]}
"""

    revised = call_llm(prompt)  # ✅ FIXED (no model param)

    state["study_plan"] = revised
    return state
