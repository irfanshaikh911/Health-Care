"""
Treatment Rating API Endpoints
"""

from fastapi import APIRouter, HTTPException
from typing import List
from app.services.treatment_rating_service import treatment_rating_service

router = APIRouter()


@router.get("/provider/{provider_id}")
async def get_provider_rating(provider_id: str):
    """
    Get comprehensive rating for a specific provider
    
    Args:
        provider_id: Provider ID
        
    Returns:
        Detailed rating breakdown
    """
    rating = treatment_rating_service.get_provider_rating(provider_id)
    
    if not rating:
        raise HTTPException(status_code=404, detail="Provider not found")
    
    return rating


@router.post("/compare")
async def compare_providers(provider_ids: List[str]):
    """
    Compare multiple providers
    
    Args:
        provider_ids: List of provider IDs to compare
        
    Returns:
        Comparison data with recommendations
    """
    if len(provider_ids) < 2:
        raise HTTPException(status_code=400, detail="At least 2 providers required for comparison")
    
    if len(provider_ids) > 5:
        raise HTTPException(status_code=400, detail="Maximum 5 providers can be compared")
    
    comparison = treatment_rating_service.compare_providers(provider_ids)
    
    if "error" in comparison:
        raise HTTPException(status_code=404, detail=comparison["error"])
    
    return comparison


@router.get("/procedure/{procedure_type}")
async def get_procedure_ratings(procedure_type: str, location: str = None):
    """
    Get ratings for a specific procedure
    
    Args:
        procedure_type: Type of procedure
        location: Optional location filter
        
    Returns:
        List of providers with ratings for this procedure
    """
    ratings = treatment_rating_service.get_procedure_ratings(procedure_type, location)
    
    return {
        "procedure": procedure_type,
        "location": location,
        "providers": ratings,
        "total_count": len(ratings)
    }
