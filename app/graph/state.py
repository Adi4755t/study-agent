from typing import TypedDict, Optional, List, Dict, Any

class AgentState(TypedDict):
    user_input: str
    exam_date: str

    intent: str

    days_left: Optional[int]
    urgency: Optional[str]

    syllabus_raw: Optional[str]
    syllabus_breakdown: Optional[List[Dict[str, Any]]]

    study_plan: Optional[str]
    plan_valid: Optional[bool]

    comfort_score: Optional[int]
    final_response: Optional[str]

    commitment_risk: Optional[str]
    commitment_reason: Optional[str]

