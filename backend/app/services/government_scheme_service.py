"""
Government Scheme Service - Professional Implementation
Intelligent eligibility matching and benefit calculation
"""

from typing import List, Dict, Optional
from pydantic import BaseModel, Field

from app.data_loader import get_schemes


class SchemeMatchRequest(BaseModel):
    """Request model for scheme matching"""
    age: int = Field(..., ge=0, le=120, description="Patient age")
    income_level: str = Field(..., description="Income level: BPL, APL, Middle, High")
    location: str = Field(..., description="State/City")
    treatment_cost: float = Field(..., ge=0, description="Estimated treatment cost")
    employment_status: Optional[str] = Field(None, description="Employed, Unemployed, Self-employed")
    disability: bool = Field(False, description="Has disability")
    pregnancy: bool = Field(False, description="Is pregnant")


class GovernmentSchemeService:
    """Professional government scheme service with intelligent matching"""
    
    def __init__(self):
        self.schemes = get_schemes()
    
    def suggest_schemes(self, request: SchemeMatchRequest) -> Dict:
        """
        Match user with eligible government schemes
        
        Returns ranked list of schemes with benefit calculations
        """
        eligible_schemes = []
        
        for scheme in self.schemes:
            # Check eligibility
            eligibility_result = self._check_eligibility(scheme, request)
            
            if eligibility_result['eligible']:
                # Calculate benefit
                benefit_info = self._calculate_benefit(scheme, request.treatment_cost)
                
                # Calculate eligibility score
                score = self._calculate_eligibility_score(scheme, request, eligibility_result)
                
                eligible_schemes.append({
                    **scheme,
                    "eligibility_score": score,
                    "eligibility_reasons": eligibility_result['reasons'],
                    "estimated_benefit": benefit_info['benefit_amount'],
                    "coverage_percentage": benefit_info['coverage_percent'],
                    "out_of_pocket": benefit_info['out_of_pocket'],
                    "application_difficulty": self._assess_application_difficulty(scheme),
                    "priority": self._determine_priority(scheme, benefit_info['benefit_amount'])
                })
        
        # Sort by eligibility score (descending)
        eligible_schemes.sort(key=lambda x: x['eligibility_score'], reverse=True)
        
        # Generate recommendations
        recommendation = self._generate_recommendation(eligible_schemes, request)
        
        return {
            "eligible_schemes": eligible_schemes,
            "total_eligible": len(eligible_schemes),
            "total_potential_benefit": sum(s['estimated_benefit'] for s in eligible_schemes),
            "recommendation": recommendation,
            "search_criteria": request.dict()
        }
    
    def _check_eligibility(self, scheme: Dict, request: SchemeMatchRequest) -> Dict:
        """Check if user is eligible for scheme"""
        eligibility = scheme.get('eligibility', {})
        reasons = []
        eligible = True
        
        # Check age
        age_min = eligibility.get('age_min', 0)
        age_max = eligibility.get('age_max', 999)
        if not (age_min <= request.age <= age_max):
            eligible = False
        else:
            reasons.append(f"Age requirement met ({age_min}-{age_max})")
        
        # Check income level
        required_income = eligibility.get('income_level', '')
        if required_income:
            if required_income == 'BPL' and request.income_level != 'BPL':
                eligible = False
            elif 'BPL' in required_income and request.income_level == 'BPL':
                reasons.append("Income level: BPL")
            elif request.income_level in required_income:
                reasons.append(f"Income level: {request.income_level}")
        
        # Check location
        states = eligibility.get('states', [])
        if states and 'All India' not in states:
            # Check if location matches
            location_match = any(state.lower() in request.location.lower() for state in states)
            if not location_match:
                eligible = False
            else:
                reasons.append(f"Location: {request.location}")
        else:
            reasons.append("Available nationwide")
        
        # Check employment (if required)
        if eligibility.get('employment_required') and not request.employment_status:
            eligible = False
        elif eligibility.get('employment_required'):
            reasons.append("Employment requirement met")
        
        # Check disability
        if eligibility.get('disability_required') and not request.disability:
            eligible = False
        elif request.disability and eligibility.get('disability_required'):
            reasons.append("Disability criteria met")
        
        # Check pregnancy
        if eligibility.get('pregnancy_required') and not request.pregnancy:
            eligible = False
        elif request.pregnancy and eligibility.get('pregnancy_required'):
            reasons.append("Maternity criteria met")
        
        return {
            "eligible": eligible,
            "reasons": reasons
        }
    
    def _calculate_benefit(self, scheme: Dict, treatment_cost: float) -> Dict:
        """Calculate potential benefit from scheme"""
        max_coverage = scheme.get('max_coverage', 0)
        
        # Benefit is minimum of max coverage and treatment cost
        benefit_amount = min(max_coverage, treatment_cost)
        
        # Calculate coverage percentage
        coverage_percent = (benefit_amount / treatment_cost * 100) if treatment_cost > 0 else 0
        
        # Calculate out of pocket
        out_of_pocket = max(0, treatment_cost - benefit_amount)
        
        return {
            "benefit_amount": round(benefit_amount, 2),
            "coverage_percent": round(coverage_percent, 1),
            "out_of_pocket": round(out_of_pocket, 2)
        }
    
    def _calculate_eligibility_score(
        self, 
        scheme: Dict, 
        request: SchemeMatchRequest,
        eligibility_result: Dict
    ) -> int:
        """Calculate eligibility score (0-100)"""
        score = 0
        
        # Base score for being eligible
        if eligibility_result['eligible']:
            score += 40
        
        # Coverage amount (30 points)
        max_coverage = scheme.get('max_coverage', 0)
        if max_coverage >= request.treatment_cost:
            score += 30
        elif max_coverage >= request.treatment_cost * 0.5:
            score += 20
        elif max_coverage > 0:
            score += 10
        
        # Scheme type (15 points)
        scheme_type = scheme.get('type', '')
        if 'Central Government' in scheme_type:
            score += 15
        elif 'State Government' in scheme_type:
            score += 10
        else:
            score += 5
        
        # Number of eligibility reasons (15 points)
        reasons_count = len(eligibility_result.get('reasons', []))
        score += min(reasons_count * 3, 15)
        
        return min(score, 100)
    
    def _assess_application_difficulty(self, scheme: Dict) -> str:
        """Assess difficulty of applying for scheme"""
        application_process = scheme.get('application_process', '').lower()
        
        if 'online' in application_process:
            return "Easy - Online application available"
        elif 'bank' in application_process or 'employer' in application_process:
            return "Medium - Apply through bank/employer"
        else:
            return "Medium - Apply through government office"
    
    def _determine_priority(self, scheme: Dict, benefit_amount: float) -> str:
        """Determine priority level for scheme"""
        if benefit_amount >= 100000:
            return "High"
        elif benefit_amount >= 30000:
            return "Medium"
        else:
            return "Low"
    
    def _generate_recommendation(self, eligible_schemes: List[Dict], request: SchemeMatchRequest) -> str:
        """Generate AI-powered recommendation"""
        if not eligible_schemes:
            return (
                f"Unfortunately, no government schemes found matching your criteria. "
                f"Consider checking with local health authorities for region-specific schemes."
            )
        
        top_scheme = eligible_schemes[0]
        
        recommendation = (
            f"You are eligible for {len(eligible_schemes)} government health scheme(s). "
            f"**{top_scheme['name']}** is your best match with potential coverage of "
            f"₹{top_scheme['estimated_benefit']:,.0f} ({top_scheme['coverage_percentage']:.1f}% of treatment cost). "
        )
        
        if top_scheme['coverage_percentage'] >= 80:
            recommendation += "This scheme can cover most of your treatment cost. "
        elif top_scheme['coverage_percentage'] >= 50:
            recommendation += "This scheme can cover a significant portion of your treatment cost. "
        
        # Add application info
        recommendation += f"Apply {top_scheme['application_process'].lower()}. "
        
        # Mention other schemes if available
        if len(eligible_schemes) > 1:
            recommendation += f"You may also qualify for {len(eligible_schemes) - 1} other scheme(s) for additional coverage."
        
        return recommendation


# Global instance
government_scheme_service = GovernmentSchemeService()
