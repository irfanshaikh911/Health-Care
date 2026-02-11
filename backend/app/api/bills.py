"""
Bill Verification API - Professional Implementation
Item-by-item verification with BIS compliance
"""

from fastapi import APIRouter, HTTPException

from app.services.bill_verification_service import (
    bill_verification_service,
    BillVerificationRequest
)

router = APIRouter()


@router.post("/verify")
async def verify_bill(request: BillVerificationRequest):
    """
    Verify medical bill against BIS standards and market rates
    
    Features:
    - Item-by-item verification
    - Market rate comparison
    - Overcharge detection
    - BIS compliance checking
    - Actionable recommendations
    
    Returns:
        Detailed verification report with potential savings
    """
    try:
        result = bill_verification_service.verify_bill(request)
        return {
            "success": True,
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Bill verification failed: {str(e)}")


@router.get("/bis-standards")
async def get_bis_standards():
    """Get BIS standards information"""
    from app.data_loader import get_bis_standards
    
    bis_data = get_bis_standards()
    
    return {
        "success": True,
        "data": {
            "standard": bis_data.get('bis_standard'),
            "title": bis_data.get('title'),
            "effective_date": bis_data.get('effective_date'),
            "procedures_count": len(bis_data.get('procedures', {})),
            "compliance_rules": bis_data.get('compliance_rules', {})
        }
    }
