from .ai_service import AIService
from ..schemas.analyze_schema import AnalyzeRequest, AnalyzeResponse

class IshikawaService:
    def __init__(self):
        self.ai_service = AIService()

    async def get_analysis(self, request: AnalyzeRequest) -> AnalyzeResponse:
        system_prompt = """
        You are an expert debugger and system analyst. 
        Analyze the given problem and context.
        Provide your analysis in a structured JSON format with:
        - ishikawa_data: A list of objects with 'category' (e.g. Code, Environment, Logic, Data, Human, Material) and 'causes' (a list of detailed potential causes).
        - debug_steps: A list of ordered, actionable steps to troubleshoot the issue.
        - assumptions: A list of assumptions being made about the problem or context.
        - primary_causes: The top 2-3 most likely root causes.
        """
        
        user_prompt = f"Problem Statement: {request.problem_statement}\nContext: {request.context or 'No additional context'}"
        
        result = await self.ai_service.get_completion(user_prompt, system_prompt)
        
        return AnalyzeResponse(
            ishikawa_data=result.get("ishikawa_data", []),
            debug_steps=result.get("debug_steps", []),
            assumptions=result.get("assumptions", []),
            primary_causes=result.get("primary_causes", [])
        )
