"""
Provider Service - Hospital/Provider Directory
Manages provider information, search, and filtering
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
import json
from pathlib import Path

from app.models.schemas import (
    Provider, ProviderSearchRequest, ProviderSearchResponse,
    Location, Rating, Specialty
)


class ProviderService:
    """Service for managing healthcare providers"""
    
    def __init__(self):
        self.providers_cache: List[Provider] = []
        self._load_providers()
    
    def _load_providers(self):
        """Load providers from synthetic data file"""
        data_file = Path(__file__).parent.parent / "data" / "providers.json"
        
        if data_file.exists():
            with open(data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.providers_cache = [Provider(**p) for p in data.get('providers', [])]
        else:
            # Generate synthetic data if file doesn't exist
            self.providers_cache = self._generate_synthetic_providers()
    
    def _generate_synthetic_providers(self) -> List[Provider]:
        """Generate synthetic provider data for Pune-Mumbai region"""
        
        providers = []
        
        # Pune Hospitals
        pune_hospitals = [
            {
                "id": "PUN001",
                "name": "Ruby Hall Clinic",
                "type": "multi_specialty",
                "location": {
                    "city": "Pune",
                    "area": "Koregaon Park",
                    "address": "40, Sassoon Road, Pune, Maharashtra 411001",
                    "latitude": 18.5362,
                    "longitude": 73.8958,
                    "tier": 1
                },
                "specialties": ["Cardiology", "Orthopedics", "Neurology", "Oncology"],
                "rating": {
                    "overall": 4.5,
                    "cost_transparency": 4.2,
                    "treatment_quality": 4.7,
                    "patient_experience": 4.4,
                    "infrastructure": 4.6,
                    "total_reviews": 1250
                },
                "facilities": ["ICU", "Emergency", "Pharmacy", "Lab", "Radiology", "Blood Bank"],
                "insurance_accepted": ["Ayushman Bharat", "Star Health", "HDFC Ergo", "ICICI Lombard"],
                "room_categories": ["GW", "SEMI-PVT", "PVT", "DELX", "ICU"],
                "contact": {
                    "phone": "+91-20-26163900",
                    "email": "info@rubyhall.com",
                    "website": "https://rubyhall.com"
                },
                "established_year": 1959,
                "bed_count": 750,
                "verified": True
            },
            {
                "id": "PUN002",
                "name": "Sahyadri Hospital",
                "type": "multi_specialty",
                "location": {
                    "city": "Pune",
                    "area": "Deccan Gymkhana",
                    "address": "30-C, Erandwane, Pune, Maharashtra 411004",
                    "latitude": 18.5089,
                    "longitude": 73.8350,
                    "tier": 1
                },
                "specialties": ["Cardiology", "Neurosurgery", "Gastroenterology", "Urology"],
                "rating": {
                    "overall": 4.6,
                    "cost_transparency": 4.5,
                    "treatment_quality": 4.8,
                    "patient_experience": 4.5,
                    "infrastructure": 4.7,
                    "total_reviews": 980
                },
                "facilities": ["ICU", "NICU", "Emergency", "Pharmacy", "Lab", "Dialysis"],
                "insurance_accepted": ["Ayushman Bharat", "Bajaj Allianz", "Max Bupa", "Religare"],
                "room_categories": ["SEMI-PVT", "PVT", "DELX", "ICU"],
                "contact": {
                    "phone": "+91-20-67001000",
                    "email": "contact@sahyadrihospitals.com",
                    "website": "https://sahyadrihospitals.com"
                },
                "established_year": 2008,
                "bed_count": 450,
                "verified": True
            },
            {
                "id": "PUN003",
                "name": "Deenanath Mangeshkar Hospital",
                "type": "multi_specialty",
                "location": {
                    "city": "Pune",
                    "area": "Erandwane",
                    "address": "Erandwane, Pune, Maharashtra 411004",
                    "latitude": 18.5074,
                    "longitude": 73.8278,
                    "tier": 1
                },
                "specialties": ["Oncology", "Cardiology", "Nephrology", "Orthopedics"],
                "rating": {
                    "overall": 4.4,
                    "cost_transparency": 4.0,
                    "treatment_quality": 4.6,
                    "patient_experience": 4.3,
                    "infrastructure": 4.5,
                    "total_reviews": 850
                },
                "facilities": ["ICU", "Emergency", "Pharmacy", "Lab", "Cancer Center"],
                "insurance_accepted": ["Ayushman Bharat", "Star Health", "Care Health"],
                "room_categories": ["GW", "SEMI-PVT", "PVT", "DELX"],
                "contact": {
                    "phone": "+91-20-66206000",
                    "email": "info@dmhospital.org",
                    "website": "https://dmhospital.org"
                },
                "established_year": 2003,
                "bed_count": 500,
                "verified": True
            },
            {
                "id": "PUN004",
                "name": "Aditya Birla Memorial Hospital",
                "type": "multi_specialty",
                "location": {
                    "city": "Pune",
                    "area": "Chinchwad",
                    "address": "Chinchwad, Pune, Maharashtra 411033",
                    "latitude": 18.6298,
                    "longitude": 73.8050,
                    "tier": 2
                },
                "specialties": ["Cardiology", "Orthopedics", "Neurology", "Pediatrics"],
                "rating": {
                    "overall": 4.3,
                    "cost_transparency": 4.1,
                    "treatment_quality": 4.5,
                    "patient_experience": 4.2,
                    "infrastructure": 4.4,
                    "total_reviews": 720
                },
                "facilities": ["ICU", "NICU", "Emergency", "Pharmacy", "Lab"],
                "insurance_accepted": ["Ayushman Bharat", "HDFC Ergo", "ICICI Lombard"],
                "room_categories": ["GW", "SEMI-PVT", "PVT", "ICU"],
                "contact": {
                    "phone": "+91-20-66806666",
                    "email": "info@adityabirlahospital.com",
                    "website": "https://adityabirlahospital.com"
                },
                "established_year": 2014,
                "bed_count": 400,
                "verified": True
            },
            {
                "id": "PUN005",
                "name": "Jehangir Hospital",
                "type": "multi_specialty",
                "location": {
                    "city": "Pune",
                    "area": "Sassoon Road",
                    "address": "32, Sassoon Road, Pune, Maharashtra 411001",
                    "latitude": 18.5314,
                    "longitude": 73.8932,
                    "tier": 1
                },
                "specialties": ["Cardiology", "Neurology", "Gastroenterology", "Pulmonology"],
                "rating": {
                    "overall": 4.5,
                    "cost_transparency": 4.3,
                    "treatment_quality": 4.7,
                    "patient_experience": 4.4,
                    "infrastructure": 4.6,
                    "total_reviews": 1100
                },
                "facilities": ["ICU", "CCU", "Emergency", "Pharmacy", "Lab", "Blood Bank"],
                "insurance_accepted": ["Ayushman Bharat", "Star Health", "Bajaj Allianz"],
                "room_categories": ["SEMI-PVT", "PVT", "DELX", "ICU"],
                "contact": {
                    "phone": "+91-20-26059000",
                    "email": "info@jehangirhospital.com",
                    "website": "https://jehangirhospital.com"
                },
                "established_year": 1946,
                "bed_count": 350,
                "verified": True
            }
        ]
        
        # Mumbai Hospitals
        mumbai_hospitals = [
            {
                "id": "MUM001",
                "name": "Lilavati Hospital",
                "type": "multi_specialty",
                "location": {
                    "city": "Mumbai",
                    "area": "Bandra West",
                    "address": "A-791, Bandra Reclamation, Mumbai, Maharashtra 400050",
                    "latitude": 19.0596,
                    "longitude": 72.8295,
                    "tier": 1
                },
                "specialties": ["Cardiology", "Neurosurgery", "Oncology", "Transplant"],
                "rating": {
                    "overall": 4.7,
                    "cost_transparency": 4.4,
                    "treatment_quality": 4.9,
                    "patient_experience": 4.6,
                    "infrastructure": 4.8,
                    "total_reviews": 2100
                },
                "facilities": ["ICU", "NICU", "Emergency", "Pharmacy", "Lab", "Blood Bank", "Transplant Unit"],
                "insurance_accepted": ["Ayushman Bharat", "Star Health", "HDFC Ergo", "Max Bupa"],
                "room_categories": ["SEMI-PVT", "PVT", "DELX", "ICU"],
                "contact": {
                    "phone": "+91-22-26567891",
                    "email": "info@lilavatihospital.com",
                    "website": "https://lilavatihospital.com"
                },
                "established_year": 1978,
                "bed_count": 650,
                "verified": True
            },
            {
                "id": "MUM002",
                "name": "Hinduja Hospital",
                "type": "multi_specialty",
                "location": {
                    "city": "Mumbai",
                    "area": "Mahim",
                    "address": "Veer Savarkar Marg, Mahim, Mumbai, Maharashtra 400016",
                    "latitude": 19.0412,
                    "longitude": 72.8397,
                    "tier": 1
                },
                "specialties": ["Cardiology", "Neurology", "Orthopedics", "Gastroenterology"],
                "rating": {
                    "overall": 4.6,
                    "cost_transparency": 4.3,
                    "treatment_quality": 4.8,
                    "patient_experience": 4.5,
                    "infrastructure": 4.7,
                    "total_reviews": 1800
                },
                "facilities": ["ICU", "CCU", "Emergency", "Pharmacy", "Lab", "Dialysis"],
                "insurance_accepted": ["Ayushman Bharat", "ICICI Lombard", "Bajaj Allianz"],
                "room_categories": ["GW", "SEMI-PVT", "PVT", "DELX", "ICU"],
                "contact": {
                    "phone": "+91-22-24447000",
                    "email": "info@hindujahospital.com",
                    "website": "https://hindujahospital.com"
                },
                "established_year": 1951,
                "bed_count": 700,
                "verified": True
            },
            {
                "id": "MUM003",
                "name": "Breach Candy Hospital",
                "type": "multi_specialty",
                "location": {
                    "city": "Mumbai",
                    "area": "Breach Candy",
                    "address": "60-A, Bhulabhai Desai Road, Mumbai, Maharashtra 400026",
                    "latitude": 18.9676,
                    "longitude": 72.8060,
                    "tier": 1
                },
                "specialties": ["Cardiology", "Orthopedics", "Neurology", "Maternity"],
                "rating": {
                    "overall": 4.5,
                    "cost_transparency": 4.2,
                    "treatment_quality": 4.7,
                    "patient_experience": 4.4,
                    "infrastructure": 4.6,
                    "total_reviews": 1500
                },
                "facilities": ["ICU", "NICU", "Emergency", "Pharmacy", "Lab"],
                "insurance_accepted": ["Star Health", "HDFC Ergo", "Max Bupa"],
                "room_categories": ["PVT", "DELX", "ICU"],
                "contact": {
                    "phone": "+91-22-23667788",
                    "email": "info@breachcandyhospital.org",
                    "website": "https://breachcandyhospital.org"
                },
                "established_year": 1950,
                "bed_count": 450,
                "verified": True
            }
        ]
        
        # Combine all hospitals
        all_hospitals = pune_hospitals + mumbai_hospitals
        
        # Convert to Provider objects
        for hospital in all_hospitals:
            providers.append(Provider(**hospital))
        
        return providers
    
    def search_providers(self, request: ProviderSearchRequest) -> ProviderSearchResponse:
        """Search providers based on filters"""
        
        filtered = self.providers_cache
        
        # Filter by city
        if request.city:
            filtered = [p for p in filtered if p.location.city.lower() == request.city.lower()]
        
        # Filter by specialty
        if request.specialty:
            filtered = [p for p in filtered if request.specialty in p.specialties]
        
        # Filter by minimum rating
        if request.min_rating:
            filtered = [p for p in filtered if p.rating.overall >= request.min_rating]
        
        # Filter by insurance
        if request.insurance_provider:
            filtered = [p for p in filtered if request.insurance_provider in p.insurance_accepted]
        
        # Sort by rating (default) or distance
        if request.sort_by == "rating":
            filtered.sort(key=lambda p: p.rating.overall, reverse=True)
        elif request.sort_by == "reviews":
            filtered.sort(key=lambda p: p.rating.total_reviews, reverse=True)
        
        # Pagination
        total = len(filtered)
        start = (request.page - 1) * request.page_size
        end = start + request.page_size
        paginated = filtered[start:end]
        
        return ProviderSearchResponse(
            providers=paginated,
            total=total,
            page=request.page,
            page_size=request.page_size,
            total_pages=(total + request.page_size - 1) // request.page_size
        )
    
    def get_provider_by_id(self, provider_id: str) -> Optional[Provider]:
        """Get provider by ID"""
        for provider in self.providers_cache:
            if provider.id == provider_id:
                return provider
        return None
    
    def get_specialties(self) -> List[str]:
        """Get all unique specialties"""
        specialties = set()
        for provider in self.providers_cache:
            specialties.update(provider.specialties)
        return sorted(list(specialties))
    
    def get_cities(self) -> List[str]:
        """Get all unique cities"""
        cities = set()
        for provider in self.providers_cache:
            cities.add(provider.location.city)
        return sorted(list(cities))


# Singleton instance
provider_service = ProviderService()
