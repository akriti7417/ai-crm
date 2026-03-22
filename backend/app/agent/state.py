from typing import TypedDict, Optional

class AgentState(TypedDict):
    message: str
    structured_data: Optional[dict]
    intent: Optional[str]