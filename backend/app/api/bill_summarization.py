"""
API endpoints for bill summarization
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.bill_summarization_service import BillSummarizationService

router = APIRouter(prefix="/api/ai", tags=["AI Analysis"])


class BillSummarizationRequest(BaseModel):
    """Request for bill summarization"""
    bill_id: str


class BillSummarizationResponse(BaseModel):
    """Response from bill summarization"""
    plain_language_summary: str
    key_findings: List[str]
    unusual_charges: List[str]


@router.post("/summarize-bill", response_model=BillSummarizationResponse)
async def summarize_bill(request: BillSummarizationRequest):
    """
    Generate plain-language summary of medical bill using AI
    
    Returns:
    - Patient-friendly summary
    - Key findings
    - Unusual charges detected
    """
    try:
        # In a real implementation, fetch bill data from database using bill_id
        # For now, using mock data
        bill_items = [
            {"description": "Room Charges (Private)", "amount": 15000, "category": "Accommodation"},
            {"description": "Consultation Fee", "amount": 2000, "category": "Doctor Fees"},
            {"description": "Laboratory Tests", "amount": 5000, "category": "Diagnostics"},
            {"description": "Medications", "amount": 8000, "category": "Pharmacy"},
            {"description": "Nursing Charges", "amount": 3000, "category": "Nursing"},
        ]
        
        service = BillSummarizationService()
        summary = await service.summarize_bill(
            bill_text="",  # Would come from OCR
            bill_items=bill_items
        )
        
        return BillSummarizationResponse(**summary)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error summarizing bill: {str(e)}")
