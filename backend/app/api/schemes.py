"""
Government Schemes API - Professional Implementation
Intelligent eligibility matching and benefit calculation
"""

from fastapi import APIRouter, HTTPException

from app.services.government_scheme_service import (
    government_scheme_service,
    SchemeMatchRequest
)

router = APIRouter()


@router.post("/suggest")
async def suggest_schemes(request: SchemeMatchRequest):
    """
    Match user with eligible government health schemes
    
    Features:
    - Intelligent eligibility matching
    - Benefit calculation
    - Priority scoring
    - Application guidance
    
    Returns:
        Ranked list of eligible schemes with benefit estimates
    """
    try:
        result = government_scheme_service.suggest_schemes(request)
        return {
            "success": True,
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Scheme matching failed: {str(e)}")


@router.get("/all")
async def get_all_schemes():
    """Get all available government schemes"""
    from app.data_loader import get_schemes
    
    schemes = get_schemes()
    
    # Group by type
    by_type = {}
    for scheme in schemes:
        scheme_type = scheme.get('type', 'Other')
        if scheme_type not in by_type:
            by_type[scheme_type] = []
        by_type[scheme_type].append({
            "scheme_id": scheme['scheme_id'],
            "name": scheme['name'],
            "max_coverage": scheme['max_coverage'],
            "description": scheme.get('description', '')
        })
    
    return {
        "success": True,
        "data": {
            "schemes": schemes,
            "by_type": by_type,
            "total": len(schemes)
        }
    }


@router.get("/{scheme_id}")
async def get_scheme_details(scheme_id: str):
    """Get detailed information about a specific scheme"""
    from app.data_loader import get_scheme_by_id
    
    scheme = get_scheme_by_id(scheme_id)
    
    if not scheme:
        raise HTTPException(status_code=404, detail=f"Scheme {scheme_id} not found")
    
    return {
        "success": True,
        "data": scheme
    }
