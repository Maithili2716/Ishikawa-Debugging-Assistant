import os
import json
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = os.getenv("OPENAI_MODEL", "gpt-4-turbo")

    async def get_completion(self, prompt: str, system_prompt: str = "You are a helpful debugging assistant."):
        if not os.getenv("OPENAI_API_KEY"):
             return self._get_mock_response()
             
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"Error calling OpenAI: {e}")
            return self._get_mock_response()

    def _get_mock_response(self):
        # Fallback mock response for testing without API key
        return {
            "ishikawa_data": [
                {"category": "Code", "causes": ["Syntax error in line 45", "Missing import", "Type mismatch"]},
                {"category": "Environment", "causes": ["Python version mismatch", "Missing dependencies", "PEP 668 restrictions"]},
                {"category": "Logic", "causes": ["Off-by-one error", "Infinite loop", "Improper state handling"]},
                {"category": "Data", "causes": ["Undefined variable", "Null pointer reference", "Empty list access"]}
            ],
            "debug_steps": [
                "Verify virtual environment is active",
                "Check for syntax errors in the main module",
                "Validate the input data structure"
            ],
            "assumptions": [
                "User is using Python 3.10+",
                "Dependencies are installed in the venv"
            ],
            "primary_causes": [
                "Environment configuration issue",
                "Missing dependency in requirements.txt"
            ]
        }
