"""
Provider Search API - Professional Implementation
Enhanced with real data and intelligent filtering
"""

from fastapi import APIRouter, HTTPException
from typing import Optional

from app.services.provider_search_service import (
    provider_search_service,
    ProviderSearchRequest
)

router = APIRouter()


@router.post("/search")
async def search_providers(request: ProviderSearchRequest):
    """
    Intelligent provider search with multi-criteria filtering
    
    Features:
    - Multi-criteria filtering (specialty, procedure, rating, insurance, budget)
    - Quality scoring
    - AI-powered recommendations
    - Hospital comparison
    
    Returns:
        Providers list with enriched data and AI recommendation
    """
    try:
        result = provider_search_service.search_providers(request)
        return {
            "success": True,
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")


@router.get("/cities")
async def get_supported_cities():
    """Get list of supported cities"""
    return {
        "success": True,
        "data": {
            "cities": ["Pune", "Mumbai"],
            "total": 2
        }
    }


@router.get("/specialties")
async def get_specialties():
    """Get list of available medical specialties"""
    specialties = [
        "Cardiology",
        "Orthopedics",
        "Neurology",
        "Oncology",
        "Gastroenterology",
        "Urology",
        "Pediatrics",
        "Gynecology",
        "ENT",
        "Ophthalmology"
    ]
    return {
        "success": True,
        "data": {
            "specialties": specialties,
            "total": len(specialties)
        }
    }


@router.get("/insurance-providers")
async def get_insurance_providers():
    """Get list of accepted insurance providers"""
    providers = [
        "Star Health",
        "HDFC ERGO",
        "ICICI Lombard",
        "Care Health",
        "Bajaj Allianz",
        "Max Bupa",
        "Reliance Health",
        "National Insurance"
    ]
    return {
        "success": True,
        "data": {
            "providers": providers,
            "total": len(providers)
        }
    }
