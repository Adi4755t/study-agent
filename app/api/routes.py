from fastapi import APIRouter
from app.graph.graph import build_graph

router = APIRouter()

_graph = None

def get_graph():
    global _graph
    if _graph is None:
        _graph = build_graph()
    return _graph


@router.post("/agent")
def run_agent(payload: dict):
    graph = get_graph()

    state = {
        "user_input": payload["message"],
        "exam_date": payload["exam_date"],
        "syllabus_raw": payload.get("syllabus"),

        "intent": "",
        "days_left": None,
        "urgency": None,
        "syllabus_breakdown": None,

        "study_plan": None,
        "plan_valid": None,
        "comfort_score": None,
        "final_response": None,
    }

    return graph.invoke(state)
