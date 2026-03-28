from pydantic import BaseModel
from typing import List, Optional, Dict

class AnalyzeRequest(BaseModel):
    problem_statement: str
    context: Optional[str] = None

class IshikawaCause(BaseModel):
    category: str
    causes: List[str]

class AnalyzeResponse(BaseModel):
    ishikawa_data: List[IshikawaCause]
    debug_steps: List[str]
    assumptions: List[str]
    primary_causes: List[str]
