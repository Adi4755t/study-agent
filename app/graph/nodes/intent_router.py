from app.graph.state import AgentState

def intent_router(state: AgentState) -> AgentState:
    text = state["user_input"].lower()

    if "syllabus" in text or "breakdown" in text:
        state["intent"] = "syllabus"

    elif "stress" in text or "anxious" in text:
        state["intent"] = "therapy"

    elif (
        "plan" in text
        or "schedule" in text
        or "study" in text
        or "hours" in text
        or "every day" in text
        or "daily" in text
        or "no breaks" in text
        or "without breaks" in text
    ):
        state["intent"] = "plan"

    else:
        state["intent"] = "awareness"

    return state
