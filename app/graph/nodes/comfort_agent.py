from app.graph.state import AgentState
from app.graph.nodes.llm import call_llm

def comfort_agent(state: AgentState) -> AgentState:
    if not state.get("study_plan"):
        state["comfort_score"] = 100
        return state

    prompt = f"""
You are a mental wellness evaluator for students.

Analyze the following study plan and estimate how comfortable it is mentally.

Consider:
- Daily workload
- Breaks
- Intensity
- Urgency level
- Risk of burnout

Return ONLY a number between 0 and 100.

Study plan:
{state["study_plan"]}

Urgency: {state["urgency"]}
Days left: {state["days_left"]}
"""

    response = call_llm(prompt).strip()

    try:
        score = int("".join(filter(str.isdigit, response)))
        score = max(0, min(100, score))
    except Exception:
        score = 60  # safe fallback

    state["comfort_score"] = score
    return state
