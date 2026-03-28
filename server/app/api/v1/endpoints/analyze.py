from fastapi import APIRouter, Depends
from ....schemas.analyze_schema import AnalyzeRequest, AnalyzeResponse
from ....services.ishikawa_service import IshikawaService

router = APIRouter()

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_problem(request: AnalyzeRequest, service: IshikawaService = Depends()):
    return await service.get_analysis(request)
