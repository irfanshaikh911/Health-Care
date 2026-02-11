"""
API endpoints for symptom analysis
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.symptom_analysis_service import SymptomAnalysisService

router = APIRouter(prefix="/api/ai", tags=["AI Analysis"])


class SymptomAnalysisRequest(BaseModel):
    """Request for symptom analysis"""
    treatment: str
    symptoms: str
    duration: str
    previous_treatment: str


class SymptomAnalysisResponse(BaseModel):
    """Response from symptom analysis"""
    summary: str
    surgery_required: bool
    estimated_days: int
    urgency: str
    recommendations: List[str]


@router.post("/analyze-symptoms", response_model=SymptomAnalysisResponse)
async def analyze_symptoms(request: SymptomAnalysisRequest):
    """
    Analyze patient symptoms using AI
    
    Returns medical analysis including:
    - Treatment summary
    - Surgery necessity
    - Estimated duration
    - Urgency level
    - Recommendations
    """
    try:
        service = SymptomAnalysisService()
        analysis = await service.analyze_symptoms(
            treatment=request.treatment,
            symptoms=request.symptoms,
            duration=request.duration,
            previous_treatment=request.previous_treatment
        )
        
        return SymptomAnalysisResponse(**analysis)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing symptoms: {str(e)}")
