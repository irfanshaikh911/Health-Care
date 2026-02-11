"""
Cost Estimation API - Professional Implementation
Real cost calculations with hospital comparison
"""

from fastapi import APIRouter, HTTPException

from app.services.cost_estimation_service import (
    cost_estimation_service,
    CostEstimationRequest
)

router = APIRouter()


@router.post("/estimate")
async def estimate_cost(request: CostEstimationRequest):
    """
    Calculate detailed cost estimate for medical procedure
    
    Features:
    - Real cost calculation from hospital data
    - Hospital-wise comparison
    - Insurance coverage estimation
    - BIS compliance checking
    - Detailed breakdown
    
    Returns:
        Comprehensive cost estimate with breakdown and hospital comparison
    """
    try:
        result = cost_estimation_service.estimate_cost(request)
        return {
            "success": True,
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Cost estimation failed: {str(e)}")


@router.get("/procedures")
async def get_procedures():
    """Get list of available procedures"""
    from app.data_loader import get_procedures
    
    procedures = get_procedures()
    
    # Group by category
    by_category = {}
    for proc in procedures:
        category = proc.get('category', 'Other')
        if category not in by_category:
            by_category[category] = []
        by_category[category].append({
            "name": proc['name'],
            "cost_range": proc['cost_range'],
            "duration_days": proc.get('duration_days')
        })
    
    return {
        "success": True,
        "data": {
            "procedures": procedures,
            "by_category": by_category,
            "total": len(procedures)
        }
    }


@router.get("/room-types")
async def get_room_types():
    """Get available room types"""
    room_types = [
        {"value": "general", "label": "General Ward", "description": "Shared room with basic facilities"},
        {"value": "semi_private", "label": "Semi-Private", "description": "Shared room with 2-4 beds"},
        {"value": "private", "label": "Private Room", "description": "Single occupancy with attached bathroom"},
        {"value": "deluxe", "label": "Deluxe Room", "description": "Premium single room with extra amenities"}
    ]
    return {
        "success": True,
        "data": {
            "room_types": room_types
        }
    }
