from datetime import datetime
from app.graph.state import AgentState

def exam_awareness(state: AgentState) -> AgentState:
    exam_date = datetime.fromisoformat(state["exam_date"])
    today = datetime.now()

    days_left = (exam_date - today).days
    state["days_left"] = days_left

    if days_left <= 7:
        state["urgency"] = "HIGH"
    elif days_left <= 21:
        state["urgency"] = "MEDIUM"
    else:
        state["urgency"] = "LOW"

    state["final_response"] = (
        f"Your exam is in {days_left} days. "
        f"Urgency level: {state['urgency']}."
    )

    return state
