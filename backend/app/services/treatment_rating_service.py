"""
Treatment Rating Service
Provides ratings and reviews for healthcare providers and procedures
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
import statistics


class TreatmentRatingService:
    """Service for calculating and managing treatment ratings"""
    
    def __init__(self):
        # Sample rating data (in production, this would come from database)
        self.ratings_data = self._generate_sample_ratings()
    
    def _generate_sample_ratings(self) -> Dict[str, Any]:
        """Generate sample rating data for providers"""
        return {
            "PUN001": {  # Ruby Hall Clinic
                "clinical_outcomes": {
                    "success_rate": 94.5,
                    "complication_rate": 3.2,
                    "readmission_rate": 4.1,
                    "avg_recovery_days": 12
                },
                "patient_experience": {
                    "overall_satisfaction": 4.5,
                    "communication": 4.6,
                    "wait_time": 4.2,
                    "staff_courtesy": 4.7,
                    "facility_quality": 4.8
                },
                "cost_effectiveness": {
                    "cost_per_success": 6900,
                    "value_score": 4.3,
                    "price_transparency": 4.5,
                    "billing_accuracy": 4.4
                },
                "total_reviews": 1250,
                "verified_reviews": 980
            },
            "PUN002": {  # Sahyadri Hospital
                "clinical_outcomes": {
                    "success_rate": 96.2,
                    "complication_rate": 2.1,
                    "readmission_rate": 2.8,
                    "avg_recovery_days": 10
                },
                "patient_experience": {
                    "overall_satisfaction": 4.6,
                    "communication": 4.7,
                    "wait_time": 4.4,
                    "staff_courtesy": 4.8,
                    "facility_quality": 4.9
                },
                "cost_effectiveness": {
                    "cost_per_success": 6215,
                    "value_score": 4.6,
                    "price_transparency": 4.7,
                    "billing_accuracy": 4.6
                },
                "total_reviews": 980,
                "verified_reviews": 820
            },
            "MUM001": {  # Lilavati Hospital
                "clinical_outcomes": {
                    "success_rate": 97.1,
                    "complication_rate": 1.8,
                    "readmission_rate": 2.2,
                    "avg_recovery_days": 9
                },
                "patient_experience": {
                    "overall_satisfaction": 4.7,
                    "communication": 4.8,
                    "wait_time": 4.3,
                    "staff_courtesy": 4.9,
                    "facility_quality": 5.0
                },
                "cost_effectiveness": {
                    "cost_per_success": 8085,
                    "value_score": 4.4,
                    "price_transparency": 4.6,
                    "billing_accuracy": 4.7
                },
                "total_reviews": 2100,
                "verified_reviews": 1850
            }
        }
    
    def get_provider_rating(self, provider_id: str) -> Optional[Dict[str, Any]]:
        """Get comprehensive rating for a provider"""
        if provider_id not in self.ratings_data:
            return None
        
        data = self.ratings_data[provider_id]
        
        # Calculate overall rating
        clinical_score = self._calculate_clinical_score(data["clinical_outcomes"])
        experience_score = statistics.mean(data["patient_experience"].values())
        cost_score = statistics.mean([
            data["cost_effectiveness"]["value_score"],
            data["cost_effectiveness"]["price_transparency"],
            data["cost_effectiveness"]["billing_accuracy"]
        ])
        
        overall_rating = (clinical_score * 0.4 + experience_score * 0.4 + cost_score * 0.2)
        
        return {
            "provider_id": provider_id,
            "overall_rating": round(overall_rating, 2),
            "clinical_outcomes": data["clinical_outcomes"],
            "patient_experience": data["patient_experience"],
            "cost_effectiveness": data["cost_effectiveness"],
            "total_reviews": data["total_reviews"],
            "verified_reviews": data["verified_reviews"],
            "confidence_level": self._calculate_confidence(data["total_reviews"]),
            "last_updated": datetime.now().isoformat()
        }
    
    def _calculate_clinical_score(self, outcomes: Dict[str, float]) -> float:
        """Calculate clinical score from outcomes"""
        # Normalize success rate to 0-5 scale
        success_score = (outcomes["success_rate"] / 100) * 5
        
        # Penalize for complications and readmissions
        complication_penalty = (outcomes["complication_rate"] / 100) * 2
        readmission_penalty = (outcomes["readmission_rate"] / 100) * 2
        
        # Bonus for faster recovery
        recovery_bonus = max(0, (15 - outcomes["avg_recovery_days"]) / 15)
        
        score = success_score - complication_penalty - readmission_penalty + recovery_bonus
        return max(0, min(5, score))
    
    def _calculate_confidence(self, total_reviews: int) -> str:
        """Calculate confidence level based on review count"""
        if total_reviews >= 1000:
            return "Very High"
        elif total_reviews >= 500:
            return "High"
        elif total_reviews >= 100:
            return "Medium"
        else:
            return "Low"
    
    def compare_providers(self, provider_ids: List[str]) -> Dict[str, Any]:
        """Compare multiple providers"""
        comparisons = []
        
        for provider_id in provider_ids:
            rating = self.get_provider_rating(provider_id)
            if rating:
                comparisons.append(rating)
        
        if not comparisons:
            return {"error": "No valid providers found"}
        
        # Find best in each category
        best_clinical = max(comparisons, key=lambda x: self._calculate_clinical_score(x["clinical_outcomes"]))
        best_experience = max(comparisons, key=lambda x: statistics.mean(x["patient_experience"].values()))
        best_value = min(comparisons, key=lambda x: x["cost_effectiveness"]["cost_per_success"])
        
        return {
            "providers": comparisons,
            "recommendations": {
                "best_clinical": best_clinical["provider_id"],
                "best_experience": best_experience["provider_id"],
                "best_value": best_value["provider_id"]
            }
        }
    
    def get_procedure_ratings(self, procedure_type: str, location: str = None) -> List[Dict[str, Any]]:
        """Get ratings for a specific procedure"""
        # In production, filter by procedure type and location
        all_ratings = []
        
        for provider_id in self.ratings_data.keys():
            rating = self.get_provider_rating(provider_id)
            if rating:
                all_ratings.append(rating)
        
        # Sort by overall rating
        all_ratings.sort(key=lambda x: x["overall_rating"], reverse=True)
        
        return all_ratings


# Global service instance
treatment_rating_service = TreatmentRatingService()
