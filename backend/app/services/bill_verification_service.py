"""
Bill Verification Service - Professional Implementation
Item-by-item verification against BIS standards and market rates
"""

from typing import List, Dict, Optional
from pydantic import BaseModel, Field
import statistics

from app.data_loader import get_bis_standards, get_hospitals


class BillItem(BaseModel):
    """Individual bill item"""
    name: str
    quantity: int = 1
    unit_price: float
    total: float


class BillVerificationRequest(BaseModel):
    """Request model for bill verification"""
    hospital_name: str
    city: str
    items: List[BillItem]
    total_billed: float
    procedure: Optional[str] = None


class BillVerificationService:
    """Professional bill verification service with BIS compliance checking"""
    
    def __init__(self):
        self.bis_standards = get_bis_standards()
    
    def verify_bill(self, request: BillVerificationRequest) -> Dict:
        """
        Verify bill against BIS standards and market rates
        
        Returns detailed verification with overcharge detection
        """
        verification_results = []
        total_fair_estimate = 0
        total_billed = 0
        
        # Verify each item
        for item in request.items:
            item_verification = self._verify_item(item, request.city)
            verification_results.append(item_verification)
            
            total_fair_estimate += item_verification['fair_estimate']
            total_billed += item.total
        
        # Calculate overall metrics
        total_variance = total_billed - total_fair_estimate
        variance_percent = (total_variance / total_fair_estimate * 100) if total_fair_estimate > 0 else 0
        
        # Determine overall status
        if variance_percent <= 10:
            overall_status = "fair"
            status_message = "Bill appears to be within acceptable range"
        elif variance_percent <= 25:
            overall_status = "slightly_high"
            status_message = "Bill is slightly higher than market average"
        else:
            overall_status = "overcharged"
            status_message = "Bill appears to have significant overcharges"
        
        # Check BIS compliance
        bis_compliance = self._check_bis_compliance(request, total_billed)
        
        # Generate summary
        summary = self._generate_summary(
            verification_results, 
            total_billed, 
            total_fair_estimate,
            variance_percent,
            overall_status
        )
        
        return {
            "hospital_name": request.hospital_name,
            "city": request.city,
            "total_billed": round(total_billed, 2),
            "fair_estimate": round(total_fair_estimate, 2),
            "potential_savings": round(max(0, total_variance), 2),
            "variance_percent": round(variance_percent, 1),
            "overall_status": overall_status,
            "status_message": status_message,
            "items": verification_results,
            "bis_compliance": bis_compliance,
            "summary": summary,
            "recommendations": self._generate_recommendations(verification_results, overall_status)
        }
    
    def _verify_item(self, item: BillItem, city: str) -> Dict:
        """Verify individual bill item"""
        # Get market rate for this item
        market_rate = self._get_market_rate(item.name, city)
        
        if market_rate is None:
            # No data available
            return {
                "item_name": item.name,
                "quantity": item.quantity,
                "billed_price": item.unit_price,
                "billed_total": item.total,
                "market_average": None,
                "fair_estimate": item.total,
                "variance": 0,
                "variance_percent": 0,
                "status": "no_data",
                "message": "No market data available for comparison"
            }
        
        fair_estimate = market_rate * item.quantity
        variance = item.total - fair_estimate
        variance_percent = (variance / fair_estimate * 100) if fair_estimate > 0 else 0
        
        # Determine status
        if variance_percent <= 10:
            status = "fair"
            message = "Within acceptable range"
        elif variance_percent <= 25:
            status = "slightly_high"
            message = f"{variance_percent:.1f}% above market average"
        else:
            status = "overcharged"
            message = f"{variance_percent:.1f}% above market average - possible overcharge"
        
        return {
            "item_name": item.name,
            "quantity": item.quantity,
            "billed_price": round(item.unit_price, 2),
            "billed_total": round(item.total, 2),
            "market_average": round(market_rate, 2),
            "fair_estimate": round(fair_estimate, 2),
            "variance": round(variance, 2),
            "variance_percent": round(variance_percent, 1),
            "status": status,
            "message": message
        }
    
    def _get_market_rate(self, item_name: str, city: str) -> Optional[float]:
        """Get market rate for item from BIS standards or hospital data"""
        item_lower = item_name.lower()
        
        # Check BIS standards first
        bis_data = self.bis_standards
        
        # Check diagnostic tests
        if 'diagnostic_tests' in bis_data:
            for test_name, test_data in bis_data['diagnostic_tests'].items():
                if test_name.lower() in item_lower or item_lower in test_name.lower():
                    return test_data['standard_price']
        
        # Check room charges
        if 'room' in item_lower or 'bed' in item_lower:
            room_charges = bis_data.get('room_charges', {})
            if 'icu' in item_lower:
                return room_charges.get('icu', {}).get('standard_price_per_day', 12000)
            elif 'private' in item_lower:
                return room_charges.get('private', {}).get('standard_price_per_day', 7000)
            elif 'semi' in item_lower:
                return room_charges.get('semi_private', {}).get('standard_price_per_day', 3500)
            else:
                return room_charges.get('general_ward', {}).get('standard_price_per_day', 1800)
        
        # Check consultation
        if 'consultation' in item_lower or 'doctor' in item_lower or 'visit' in item_lower:
            consultation = bis_data.get('consultation_fees', {})
            if 'specialist' in item_lower or 'super' in item_lower:
                return consultation.get('specialist', {}).get('standard_price', 1200)
            else:
                return consultation.get('general_physician', {}).get('standard_price', 600)
        
        # Get average from hospitals in city
        hospitals = get_hospitals(city)
        if hospitals:
            # Try to find in common procedures or room charges
            rates = []
            for hospital in hospitals:
                # Check room charges
                if 'room' in item_lower:
                    room_charges = hospital.get('costs', {}).get('room_charges_per_day', {})
                    if 'icu' in item_lower and 'icu' in room_charges:
                        rates.append(room_charges['icu'])
                    elif 'private' in item_lower and 'private' in room_charges:
                        rates.append(room_charges['private'])
                    elif 'semi' in item_lower and 'semi_private' in room_charges:
                        rates.append(room_charges['semi_private'])
                    elif 'general' in item_lower and 'general' in room_charges:
                        rates.append(room_charges['general'])
            
            if rates:
                return statistics.mean(rates)
        
        # No data found
        return None
    
    def _check_bis_compliance(self, request: BillVerificationRequest, total_billed: float) -> Dict:
        """Check if bill complies with BIS standards"""
        if not request.procedure:
            return {
                "compliant": None,
                "message": "Cannot check BIS compliance without procedure information"
            }
        
        # Check if procedure has BIS standard
        bis_procedures = self.bis_standards.get('procedures', {})
        
        for proc_name, standard in bis_procedures.items():
            if request.procedure.lower() in proc_name.lower():
                acceptable_range = standard['acceptable_range']
                is_compliant = acceptable_range['min'] <= total_billed <= acceptable_range['max']
                
                return {
                    "compliant": is_compliant,
                    "bis_standard": "IS 19493:2025",
                    "procedure": proc_name,
                    "standard_price": standard['standard_price'],
                    "acceptable_range": acceptable_range,
                    "actual_billed": total_billed,
                    "message": "Bill is within BIS standards" if is_compliant else "Bill exceeds BIS acceptable range"
                }
        
        return {
            "compliant": None,
            "message": f"No BIS standard found for {request.procedure}"
        }
    
    def _generate_summary(
        self, 
        items: List[Dict], 
        total_billed: float,
        fair_estimate: float,
        variance_percent: float,
        overall_status: str
    ) -> str:
        """Generate AI-powered summary of bill verification"""
        overcharged_items = [item for item in items if item['status'] == 'overcharged']
        
        summary = f"Analyzed {len(items)} items totaling ₹{total_billed:,.0f}. "
        
        if overall_status == "fair":
            summary += "The bill appears to be fair and within market standards. "
        elif overall_status == "slightly_high":
            summary += f"The bill is {variance_percent:.1f}% above market average. "
        else:
            summary += f"The bill is {variance_percent:.1f}% above market average, indicating potential overcharges. "
        
        if overcharged_items:
            summary += f"Found {len(overcharged_items)} item(s) with significant overcharges: "
            item_names = [item['item_name'] for item in overcharged_items[:3]]
            summary += ", ".join(item_names)
            if len(overcharged_items) > 3:
                summary += f", and {len(overcharged_items) - 3} more"
            summary += ". "
        
        potential_savings = total_billed - fair_estimate
        if potential_savings > 0:
            summary += f"Potential savings: ₹{potential_savings:,.0f}."
        
        return summary
    
    def _generate_recommendations(self, items: List[Dict], overall_status: str) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        if overall_status == "overcharged":
            recommendations.append("Request itemized bill with detailed breakdown")
            recommendations.append("Question items with significant variance from market rates")
            recommendations.append("Consider getting a second opinion from another hospital")
        
        overcharged_items = [item for item in items if item['status'] == 'overcharged']
        if overcharged_items:
            for item in overcharged_items[:3]:
                recommendations.append(
                    f"Verify charges for '{item['item_name']}' - billed at ₹{item['billed_total']:,.0f} "
                    f"vs market average ₹{item['fair_estimate']:,.0f}"
                )
        
        if overall_status == "fair":
            recommendations.append("Bill appears reasonable - proceed with payment")
        
        recommendations.append("Keep all bills and receipts for insurance claims")
        
        return recommendations


# Global instance
bill_verification_service = BillVerificationService()
