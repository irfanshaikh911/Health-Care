"""
AI Service API Endpoints
"""

from fastapi import APIRouter, HTTPException
from typing import Optional

from app.models.schemas import ChatRequest, ChatResponse
from app.services.ai_service import ai_service

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Chat with HealthClear AI assistant
    
    Powered by Grok from x.ai
    
    Provides:
    - Healthcare navigation assistance
    - Medical procedure explanations
    - Cost guidance
    - Provider recommendations
    - Bill verification insights
    """
    try:
        return await ai_service.chat(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health-tip")
async def get_health_tip():
    """Get a daily health tip"""
    try:
        tip = await ai_service.get_health_tip()
        return {"tip": tip}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
