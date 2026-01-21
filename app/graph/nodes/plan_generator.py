from app.graph.state import AgentState
from app.graph.nodes.llm import call_llm

def plan_generator(state: AgentState) -> AgentState:
    syllabus = state.get("syllabus_breakdown")

    if syllabus:
        syllabus_text = "\n".join(
            f"- {u['unit']}: {', '.join(u['topics'])} ({u['effort']})"
            for u in syllabus
        )
    else:
        syllabus_text = "No structured syllabus available."

    prompt = f"""
The user described their intended study approach below.

First, create a study plan that FOLLOWS the user's stated intentions
(even if they seem intense or unhealthy).
Do NOT correct or optimize it yet.

User statement:
{state["user_input"]}

Context:
Days left: {state['days_left']}
Urgency: {state['urgency']}

Syllabus:
{syllabus_text}

Format the output clearly as a study plan using bullet points.
"""

    state["study_plan"] = call_llm(prompt)
    return state
