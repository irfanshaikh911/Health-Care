"""
Cost Estimation Service - Professional Implementation
Real cost calculations based on hospital data and BIS standards
"""

from typing import List, Dict, Optional
from pydantic import BaseModel, Field
import statistics

from app.data_loader import (
    get_hospitals,
    get_procedure_by_name,
    search_hospitals_by_procedure,
    get_bis_standards
)


class CostEstimationRequest(BaseModel):
    """Request model for cost estimation"""
    procedure: str = Field(..., description="Medical procedure name")
    city: str = Field(..., description="City (Pune/Mumbai)")
    room_type: str = Field("semi_private", description="Room type: general, semi_private, private, deluxe")
    insurance: Optional[str] = Field(None, description="Insurance company")
    duration_days: Optional[int] = Field(None, description="Expected hospital stay duration")


class CostEstimationService:
    """Professional cost estimation service with real calculations"""
    
    def __init__(self):
        self.bis_standards = get_bis_standards()
    
    def estimate_cost(self, request: CostEstimationRequest) -> Dict:
        """
        Calculate realistic cost estimate based on actual hospital data
        
        Returns comprehensive cost breakdown with hospital comparison
        """
        # Find hospitals offering this procedure
        hospitals = search_hospitals_by_procedure(request.procedure, request.city)
        
        if not hospitals:
            return self._generate_fallback_estimate(request)
        
        # Get procedure info from database
        procedure_info = get_procedure_by_name(request.procedure)
        
        # Calculate costs from each hospital
        hospital_costs = []
        for hospital in hospitals:
            cost_data = self._calculate_hospital_cost(hospital, request, procedure_info)
            if cost_data:
                hospital_costs.append(cost_data)
        
        if not hospital_costs:
            return self._generate_fallback_estimate(request)
        
        # Calculate aggregate statistics
        total_costs = [c['total_cost'] for c in hospital_costs]
        estimated_cost = statistics.mean(total_costs)
        cost_range = {
            "min": min(total_costs),
            "max": max(total_costs),
            "median": statistics.median(total_costs)
        }
        
        # Get detailed breakdown
        breakdown = self._generate_cost_breakdown(hospital_costs[0], request)
        
        # Apply insurance discount if applicable
        insurance_coverage = None
        if request.insurance:
            insurance_coverage = self._calculate_insurance_coverage(
                estimated_cost, 
                request.insurance,
                procedure_info
            )
        
        # Get BIS compliance info
        bis_info = self._get_bis_compliance_info(request.procedure, estimated_cost)
        
        # Sort hospitals by cost
        hospital_costs_sorted = sorted(hospital_costs, key=lambda x: x['total_cost'])
        
        return {
            "procedure": request.procedure,
            "city": request.city,
            "estimated_cost": round(estimated_cost),
            "cost_range": cost_range,
            "breakdown": breakdown,
            "hospitals_comparison": hospital_costs_sorted[:5],  # Top 5 cheapest
            "insurance_coverage": insurance_coverage,
            "bis_compliance": bis_info,
            "total_hospitals_found": len(hospitals),
            "procedure_info": {
                "duration_days": procedure_info.get('duration_days') if procedure_info else request.duration_days,
                "recovery_weeks": procedure_info.get('recovery_weeks') if procedure_info else None,
                "success_rate": procedure_info.get('success_rate') if procedure_info else None
            }
        }
    
    def _calculate_hospital_cost(
        self, 
        hospital: Dict, 
        request: CostEstimationRequest,
        procedure_info: Optional[Dict]
    ) -> Optional[Dict]:
        """Calculate total cost for specific hospital"""
        # Get procedure cost from hospital
        proc_costs = hospital.get('costs', {}).get('common_procedures', {})
        procedure_cost_info = None
        
        for proc_name, cost_info in proc_costs.items():
            if request.procedure.lower() in proc_name.lower():
                procedure_cost_info = cost_info
                break
        
        if not procedure_cost_info:
            return None
        
        # Base procedure cost
        base_cost = procedure_cost_info.get('average', 0)
        
        # Room charges
        duration = request.duration_days or (procedure_info.get('duration_days') if procedure_info else 3)
        room_charges = hospital.get('costs', {}).get('room_charges_per_day', {})
        room_cost = room_charges.get(request.room_type, 3000) * duration
        
        # Consultation fees
        consultation = hospital.get('costs', {}).get('consultation', {})
        consultation_cost = consultation.get('specialist', 1200) * 2  # Pre and post
        
        # Total
        total_cost = base_cost + room_cost + consultation_cost
        
        return {
            "hospital_id": hospital['hospital_id'],
            "hospital_name": hospital['name'],
            "hospital_rating": hospital['rating'],
            "total_cost": round(total_cost),
            "breakdown": {
                "procedure_cost": round(base_cost),
                "room_charges": round(room_cost),
                "consultation_fees": round(consultation_cost)
            },
            "room_type": request.room_type,
            "duration_days": duration
        }
    
    def _generate_cost_breakdown(self, hospital_cost: Dict, request: CostEstimationRequest) -> List[Dict]:
        """Generate detailed cost breakdown with percentages"""
        total = hospital_cost['total_cost']
        breakdown_data = hospital_cost['breakdown']
        
        breakdown = []
        
        # Procedure cost
        proc_cost = breakdown_data['procedure_cost']
        breakdown.append({
            "item": "Procedure/Surgery",
            "amount": proc_cost,
            "percentage": round((proc_cost / total) * 100, 1)
        })
        
        # Room charges
        room_cost = breakdown_data['room_charges']
        breakdown.append({
            "item": f"Room Charges ({request.room_type}, {hospital_cost['duration_days']} days)",
            "amount": room_cost,
            "percentage": round((room_cost / total) * 100, 1)
        })
        
        # Consultation
        consult_cost = breakdown_data['consultation_fees']
        breakdown.append({
            "item": "Consultation Fees",
            "amount": consult_cost,
            "percentage": round((consult_cost / total) * 100, 1)
        })
        
        # Medications (estimated 10%)
        med_cost = round(total * 0.10)
        breakdown.append({
            "item": "Medications (estimated)",
            "amount": med_cost,
            "percentage": 10.0
        })
        
        # Diagnostics (estimated 5%)
        diag_cost = round(total * 0.05)
        breakdown.append({
            "item": "Diagnostic Tests (estimated)",
            "amount": diag_cost,
            "percentage": 5.0
        })
        
        return breakdown
    
    def _calculate_insurance_coverage(
        self, 
        estimated_cost: float, 
        insurance_company: str,
        procedure_info: Optional[Dict]
    ) -> Dict:
        """Calculate insurance coverage and out-of-pocket cost"""
        # Default coverage percentages by procedure type
        coverage_percent = 80  # Default
        
        if procedure_info:
            coverage_text = procedure_info.get('insurance_coverage', '')
            if '100%' in coverage_text:
                coverage_percent = 100
            elif '90%' in coverage_text:
                coverage_percent = 90
            elif '80%' in coverage_text:
                coverage_percent = 80
            elif '70%' in coverage_text:
                coverage_percent = 70
            elif '60%' in coverage_text:
                coverage_percent = 60
        
        covered_amount = round(estimated_cost * (coverage_percent / 100))
        out_of_pocket = round(estimated_cost - covered_amount)
        
        return {
            "insurance_company": insurance_company,
            "coverage_percentage": coverage_percent,
            "covered_amount": covered_amount,
            "out_of_pocket_cost": out_of_pocket,
            "note": f"Estimated {coverage_percent}% coverage. Actual coverage may vary based on policy terms."
        }
    
    def _get_bis_compliance_info(self, procedure: str, estimated_cost: float) -> Dict:
        """Check BIS compliance for procedure cost"""
        bis_procedures = self.bis_standards.get('procedures', {})
        
        for proc_name, standard in bis_procedures.items():
            if procedure.lower() in proc_name.lower():
                standard_price = standard['standard_price']
                acceptable_range = standard['acceptable_range']
                
                # Check if within acceptable range
                is_compliant = acceptable_range['min'] <= estimated_cost <= acceptable_range['max']
                
                variance_percent = ((estimated_cost - standard_price) / standard_price) * 100
                
                return {
                    "bis_standard": "IS 19493:2025",
                    "standard_price": standard_price,
                    "acceptable_range": acceptable_range,
                    "is_compliant": is_compliant,
                    "variance_percent": round(variance_percent, 1),
                    "status": "Within BIS standards" if is_compliant else "Above BIS standards"
                }
        
        return {
            "bis_standard": "IS 19493:2025",
            "status": "No specific BIS standard found for this procedure"
        }
    
    def _generate_fallback_estimate(self, request: CostEstimationRequest) -> Dict:
        """Generate fallback estimate when no hospital data available"""
        # Use BIS standard if available
        bis_procedures = self.bis_standards.get('procedures', {})
        
        for proc_name, standard in bis_procedures.items():
            if request.procedure.lower() in proc_name.lower():
                estimated_cost = standard['standard_price']
                cost_range = standard['acceptable_range']
                
                return {
                    "procedure": request.procedure,
                    "city": request.city,
                    "estimated_cost": estimated_cost,
                    "cost_range": cost_range,
                    "breakdown": [],
                    "hospitals_comparison": [],
                    "insurance_coverage": None,
                    "bis_compliance": {
                        "bis_standard": "IS 19493:2025",
                        "standard_price": estimated_cost,
                        "status": "Based on BIS standard (no hospital data available)"
                    },
                    "total_hospitals_found": 0,
                    "note": "Estimate based on BIS standards. No hospitals found offering this procedure in the selected city."
                }
        
        # Ultimate fallback
        return {
            "procedure": request.procedure,
            "city": request.city,
            "estimated_cost": 100000,
            "cost_range": {"min": 50000, "max": 150000, "median": 100000},
            "breakdown": [],
            "hospitals_comparison": [],
            "insurance_coverage": None,
            "bis_compliance": {"status": "No data available"},
            "total_hospitals_found": 0,
            "note": "Generic estimate. Please contact hospitals directly for accurate pricing."
        }


# Global instance
cost_estimation_service = CostEstimationService()
