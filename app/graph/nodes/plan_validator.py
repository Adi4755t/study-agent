from app.graph.state import AgentState
from app.graph.nodes.llm import call_llm

def plan_validator(state: AgentState) -> AgentState:
    prompt = f"""
Is the following study plan realistic for a student?

Plan:
{state['study_plan']}

Answer ONLY yes or no.
"""

    verdict = call_llm(prompt).lower()
    state["plan_valid"] = "yes" in verdict
    return state
