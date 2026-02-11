"""
Provider Search Service - Professional Implementation
Intelligent hospital search with multi-criteria filtering and ranking
"""

from typing import List, Dict, Optional
from pydantic import BaseModel, Field
import math

from app.data_loader import (
    get_hospitals,
    search_hospitals_by_specialty,
    search_hospitals_by_procedure,
    get_hospitals_with_insurance
)


class ProviderSearchRequest(BaseModel):
    """Request model for provider search"""
    city: Optional[str] = Field(None, description="City name (Pune/Mumbai)")
    specialty: Optional[str] = Field(None, description="Medical specialty")
    procedure: Optional[str] = Field(None, description="Specific procedure")
    min_rating: float = Field(0, ge=0, le=5, description="Minimum rating")
    insurance: Optional[str] = Field(None, description="Insurance company")
    budget_max: Optional[int] = Field(None, description="Maximum budget")
    sort_by: str = Field("rating", description="Sort criteria: rating, cost, distance")
    limit: int = Field(20, ge=1, le=50, description="Number of results")


class ProviderSearchService:
    """Professional provider search service with intelligent filtering"""
    
    def __init__(self):
        pass
    
    def search_providers(self, request: ProviderSearchRequest) -> Dict:
        """
        Intelligent provider search with multi-criteria filtering
        
        Returns:
            Dict with providers, total_found, filters_applied, and ai_recommendation
        """
        # Start with all hospitals or filter by city
        hospitals = get_hospitals(request.city)
        initial_count = len(hospitals)
        
        filters_applied = []
        
        # Filter by specialty
        if request.specialty:
            hospitals = self._filter_by_specialty(hospitals, request.specialty)
            filters_applied.append(f"Specialty: {request.specialty}")
        
        # Filter by procedure
        if request.procedure:
            hospitals = self._filter_by_procedure(hospitals, request.procedure)
            filters_applied.append(f"Procedure: {request.procedure}")
        
        # Filter by rating
        if request.min_rating > 0:
            hospitals = [h for h in hospitals if h['rating'] >= request.min_rating]
            filters_applied.append(f"Rating ≥ {request.min_rating}")
        
        # Filter by insurance
        if request.insurance:
            hospitals = [
                h for h in hospitals 
                if request.insurance in h.get('insurance', {}).get('accepted', [])
            ]
            filters_applied.append(f"Insurance: {request.insurance}")
        
        # Filter by budget (if procedure specified)
        if request.budget_max and request.procedure:
            hospitals = self._filter_by_budget(hospitals, request.procedure, request.budget_max)
            filters_applied.append(f"Budget ≤ ₹{request.budget_max:,}")
        
        # Sort hospitals
        hospitals = self._sort_hospitals(hospitals, request.sort_by, request.procedure)
        
        # Limit results
        total_found = len(hospitals)
        hospitals = hospitals[:request.limit]
        
        # Enrich with additional info
        enriched_hospitals = self._enrich_hospitals(hospitals, request.procedure)
        
        # Generate AI recommendation
        ai_recommendation = self._generate_recommendation(
            enriched_hospitals, 
            request, 
            initial_count, 
            total_found
        )
        
        return {
            "providers": enriched_hospitals,
            "total_found": total_found,
            "initial_count": initial_count,
            "filters_applied": filters_applied,
            "ai_recommendation": ai_recommendation,
            "search_criteria": request.dict()
        }
    
    def _filter_by_specialty(self, hospitals: List[Dict], specialty: str) -> List[Dict]:
        """Filter hospitals by specialty"""
        matching = []
        for hospital in hospitals:
            for dept in hospital.get('departments', []):
                if specialty.lower() in dept['name'].lower():
                    matching.append(hospital)
                    break
        return matching
    
    def _filter_by_procedure(self, hospitals: List[Dict], procedure: str) -> List[Dict]:
        """Filter hospitals by procedure"""
        matching = []
        for hospital in hospitals:
            for dept in hospital.get('departments', []):
                for proc in dept.get('procedures', []):
                    if procedure.lower() in proc.lower():
                        matching.append(hospital)
                        break
                if hospital in matching:
                    break
        return matching
    
    def _filter_by_budget(self, hospitals: List[Dict], procedure: str, budget_max: int) -> List[Dict]:
        """Filter hospitals by budget for specific procedure"""
        matching = []
        for hospital in hospitals:
            proc_costs = hospital.get('costs', {}).get('common_procedures', {})
            for proc_name, cost_info in proc_costs.items():
                if procedure.lower() in proc_name.lower():
                    if cost_info.get('min', float('inf')) <= budget_max:
                        matching.append(hospital)
                    break
        return matching
    
    def _sort_hospitals(self, hospitals: List[Dict], sort_by: str, procedure: Optional[str] = None) -> List[Dict]:
        """Sort hospitals by specified criteria"""
        if sort_by == "rating":
            return sorted(hospitals, key=lambda h: h.get('rating', 0), reverse=True)
        
        elif sort_by == "cost" and procedure:
            # Sort by procedure cost (ascending)
            def get_procedure_cost(hospital):
                proc_costs = hospital.get('costs', {}).get('common_procedures', {})
                for proc_name, cost_info in proc_costs.items():
                    if procedure.lower() in proc_name.lower():
                        return cost_info.get('average', float('inf'))
                return float('inf')
            
            return sorted(hospitals, key=get_procedure_cost)
        
        elif sort_by == "reviews":
            return sorted(hospitals, key=lambda h: h.get('total_reviews', 0), reverse=True)
        
        elif sort_by == "beds":
            return sorted(hospitals, key=lambda h: h.get('beds', {}).get('total', 0), reverse=True)
        
        else:
            # Default: rating
            return sorted(hospitals, key=lambda h: h.get('rating', 0), reverse=True)
    
    def _enrich_hospitals(self, hospitals: List[Dict], procedure: Optional[str] = None) -> List[Dict]:
        """Enrich hospital data with additional computed fields"""
        enriched = []
        
        for hospital in hospitals:
            enriched_hospital = hospital.copy()
            
            # Add procedure-specific cost if procedure specified
            if procedure:
                proc_cost = self._get_procedure_cost(hospital, procedure)
                if proc_cost:
                    enriched_hospital['procedure_cost'] = proc_cost
            
            # Add department count
            enriched_hospital['department_count'] = len(hospital.get('departments', []))
            
            # Add insurance count
            enriched_hospital['insurance_count'] = len(hospital.get('insurance', {}).get('accepted', []))
            
            # Add facilities count
            enriched_hospital['facilities_count'] = len(hospital.get('facilities', []))
            
            # Calculate quality score (0-100)
            quality_score = self._calculate_quality_score(hospital)
            enriched_hospital['quality_score'] = quality_score
            
            enriched.append(enriched_hospital)
        
        return enriched
    
    def _get_procedure_cost(self, hospital: Dict, procedure: str) -> Optional[Dict]:
        """Get cost information for specific procedure"""
        proc_costs = hospital.get('costs', {}).get('common_procedures', {})
        for proc_name, cost_info in proc_costs.items():
            if procedure.lower() in proc_name.lower():
                return {
                    "procedure_name": proc_name,
                    "min": cost_info.get('min'),
                    "max": cost_info.get('max'),
                    "average": cost_info.get('average'),
                    "includes": cost_info.get('includes', [])
                }
        return None
    
    def _calculate_quality_score(self, hospital: Dict) -> int:
        """Calculate overall quality score (0-100)"""
        score = 0
        
        # Rating (40 points)
        rating = hospital.get('rating', 0)
        score += (rating / 5.0) * 40
        
        # Accreditations (20 points)
        accreditations = hospital.get('accreditations', [])
        if 'JCI' in accreditations:
            score += 10
        if 'NABH' in accreditations:
            score += 7
        if 'NABL' in accreditations:
            score += 3
        
        # Departments (15 points)
        dept_count = len(hospital.get('departments', []))
        score += min(dept_count * 2, 15)
        
        # Facilities (15 points)
        facilities_count = len(hospital.get('facilities', []))
        score += min(facilities_count, 15)
        
        # Insurance acceptance (10 points)
        insurance_count = len(hospital.get('insurance', {}).get('accepted', []))
        score += min(insurance_count, 10)
        
        return min(int(score), 100)
    
    def _generate_recommendation(
        self, 
        hospitals: List[Dict], 
        request: ProviderSearchRequest,
        initial_count: int,
        total_found: int
    ) -> str:
        """Generate AI-powered recommendation text"""
        if not hospitals:
            return f"No hospitals found matching your criteria in {request.city or 'the selected area'}. Try adjusting your filters."
        
        top_hospital = hospitals[0]
        
        recommendation = f"Based on your search"
        
        if request.specialty:
            recommendation += f" for {request.specialty}"
        if request.procedure:
            recommendation += f" ({request.procedure})"
        
        recommendation += f", we found {total_found} hospitals"
        
        if request.city:
            recommendation += f" in {request.city}"
        
        recommendation += f". **{top_hospital['name']}** is our top recommendation with a {top_hospital['rating']}⭐ rating"
        
        # Add specific reasons
        reasons = []
        
        if top_hospital.get('quality_score', 0) >= 85:
            reasons.append("excellent quality score")
        
        accreditations = top_hospital.get('accreditations', [])
        if 'JCI' in accreditations:
            reasons.append("JCI accreditation")
        elif 'NABH' in accreditations:
            reasons.append("NABH accreditation")
        
        if top_hospital.get('total_reviews', 0) > 500:
            reasons.append(f"{top_hospital['total_reviews']} patient reviews")
        
        if request.procedure and 'procedure_cost' in top_hospital:
            cost = top_hospital['procedure_cost']['average']
            reasons.append(f"competitive pricing (₹{cost:,})")
        
        if reasons:
            recommendation += f" ({', '.join(reasons)})"
        
        recommendation += "."
        
        return recommendation


# Global instance
provider_search_service = ProviderSearchService()
