from langgraph.graph import StateGraph, END
from app.graph.state import AgentState

from app.graph.nodes.intent_router import intent_router
from app.graph.nodes.exam_awareness import exam_awareness
from app.graph.nodes.plan_generator import plan_generator
from app.graph.nodes.syllabus_agent import syllabus_agent
from app.graph.nodes.plan_validator import plan_validator
from app.graph.nodes.rewrite_agent import rewrite_agent
from app.graph.nodes.therapy_agent import therapy_agent
from app.graph.nodes.comfort_agent import comfort_agent
from app.graph.nodes.commitment_agent import commitment_agent   # ✅ NEW


# -------------------------
# ROUTER FUNCTIONS
# -------------------------
def route_by_intent(state: AgentState) -> str:
    return state["intent"]


def route_by_validation(state: AgentState) -> bool:
    return state["plan_valid"]


def build_graph():
    graph = StateGraph(AgentState)

    # -------------------------
    # NODES
    # -------------------------
    graph.add_node("intent", intent_router)

    graph.add_node("plan", plan_generator)
    graph.add_node("commitment", commitment_agent)    # ✅ NEW
    graph.add_node("comfort", comfort_agent)
    graph.add_node("awareness", exam_awareness)

    graph.add_node("syllabus", syllabus_agent)
    graph.add_node("validate", plan_validator)
    graph.add_node("rewrite", rewrite_agent)

    graph.add_node("therapy", therapy_agent)

    # -------------------------
    # ENTRY POINT
    # -------------------------
    graph.set_entry_point("intent")

    # -------------------------
    # INTENT ROUTING
    # -------------------------
    graph.add_conditional_edges(
        "intent",
        route_by_intent,
        {
            "awareness": "awareness",
            "plan": "plan",
            "therapy": "therapy",
            "syllabus": "syllabus",
        }
    )

    # -------------------------
    # PLAN FLOW (UPDATED)
    # plan → commitment → comfort → awareness → validate → rewrite loop
    # -------------------------
    graph.add_edge("plan", "commitment")       # ✅ NEW
    graph.add_edge("commitment", "comfort")    # ✅ NEW
    graph.add_edge("comfort", "awareness")
    graph.add_edge("awareness", "validate")

    graph.add_conditional_edges(
        "validate",
        route_by_validation,
        {
            True: END,
            False: "rewrite",
        }
    )

    graph.add_edge("rewrite", "validate")

    # -------------------------
    # TERMINAL NODES
    # -------------------------
    graph.add_edge("syllabus", END)
    graph.add_edge("therapy", END)
    graph.add_edge("awareness", END)

    return graph.compile()
