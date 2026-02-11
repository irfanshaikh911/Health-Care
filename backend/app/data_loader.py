"""
Data Loader Utility for HealthClear Platform
Loads and caches all JSON data files for fast access
"""

import json
import os
from typing import List, Dict, Optional
from pathlib import Path


class DataLoader:
    """Singleton class to load and cache all data files"""
    
    _instance = None
    _data_cache = {}
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DataLoader, cls).__new__(cls)
            cls._instance._load_all_data()
        return cls._instance
    
    def _get_data_path(self, filename: str) -> Path:
        """Get absolute path to data file"""
        current_dir = Path(__file__).parent
        data_dir = current_dir / "data"
        return data_dir / filename
    
    def _load_json(self, filename: str) -> Dict | List:
        """Load JSON file"""
        filepath = self._get_data_path(filename)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: {filename} not found")
            return [] if filename.endswith('s.json') else {}
        except json.JSONDecodeError as e:
            print(f"Error decoding {filename}: {e}")
            return [] if filename.endswith('s.json') else {}
    
    def _load_all_data(self):
        """Load all data files into cache"""
        print("Loading data files...")
        
        self._data_cache['hospitals'] = self._load_json('hospitals.json')
        self._data_cache['procedures'] = self._load_json('procedures.json')
        self._data_cache['schemes'] = self._load_json('government_schemes.json')
        self._data_cache['bis_standards'] = self._load_json('bis_standards.json')
        
        print(f"Loaded {len(self._data_cache['hospitals'])} hospitals")
        print(f"Loaded {len(self._data_cache['procedures'])} procedures")
        print(f"Loaded {len(self._data_cache['schemes'])} government schemes")
        print("Data loading complete!")
    
    def get_hospitals(self, city: Optional[str] = None) -> List[Dict]:
        """Get all hospitals or filter by city"""
        hospitals = self._data_cache.get('hospitals', [])
        if city:
            return [h for h in hospitals if h['city'].lower() == city.lower()]
        return hospitals
    
    def get_hospital_by_id(self, hospital_id: str) -> Optional[Dict]:
        """Get specific hospital by ID"""
        hospitals = self._data_cache.get('hospitals', [])
        for hospital in hospitals:
            if hospital['hospital_id'] == hospital_id:
                return hospital
        return None
    
    def get_procedures(self, category: Optional[str] = None) -> List[Dict]:
        """Get all procedures or filter by category"""
        procedures = self._data_cache.get('procedures', [])
        if category:
            return [p for p in procedures if p['category'].lower() == category.lower()]
        return procedures
    
    def get_procedure_by_name(self, name: str) -> Optional[Dict]:
        """Get specific procedure by name"""
        procedures = self._data_cache.get('procedures', [])
        for procedure in procedures:
            if procedure['name'].lower() == name.lower():
                return procedure
        return None
    
    def get_schemes(self) -> List[Dict]:
        """Get all government schemes"""
        return self._data_cache.get('schemes', [])
    
    def get_scheme_by_id(self, scheme_id: str) -> Optional[Dict]:
        """Get specific scheme by ID"""
        schemes = self._data_cache.get('schemes', [])
        for scheme in schemes:
            if scheme['scheme_id'] == scheme_id:
                return scheme
        return None
    
    def get_bis_standards(self) -> Dict:
        """Get BIS standards data"""
        return self._data_cache.get('bis_standards', {})
    
    def get_bis_procedure_standard(self, procedure_name: str) -> Optional[Dict]:
        """Get BIS standard for specific procedure"""
        bis_data = self.get_bis_standards()
        procedures = bis_data.get('procedures', {})
        return procedures.get(procedure_name)
    
    def search_hospitals_by_specialty(self, specialty: str, city: Optional[str] = None) -> List[Dict]:
        """Search hospitals offering a specific specialty"""
        hospitals = self.get_hospitals(city)
        matching_hospitals = []
        
        for hospital in hospitals:
            for dept in hospital.get('departments', []):
                if specialty.lower() in dept['name'].lower():
                    matching_hospitals.append(hospital)
                    break
        
        return matching_hospitals
    
    def search_hospitals_by_procedure(self, procedure: str, city: Optional[str] = None) -> List[Dict]:
        """Search hospitals offering a specific procedure"""
        hospitals = self.get_hospitals(city)
        matching_hospitals = []
        
        for hospital in hospitals:
            for dept in hospital.get('departments', []):
                for proc in dept.get('procedures', []):
                    if procedure.lower() in proc.lower():
                        matching_hospitals.append(hospital)
                        break
                if hospital in matching_hospitals:
                    break
        
        return matching_hospitals
    
    def get_hospitals_with_insurance(self, insurance_company: str, city: Optional[str] = None) -> List[Dict]:
        """Get hospitals accepting specific insurance"""
        hospitals = self.get_hospitals(city)
        return [
            h for h in hospitals 
            if insurance_company in h.get('insurance', {}).get('accepted', [])
        ]
    
    def reload_data(self):
        """Reload all data files (useful for updates)"""
        self._data_cache.clear()
        self._load_all_data()


# Global instance
data_loader = DataLoader()


# Convenience functions
def get_hospitals(city: Optional[str] = None) -> List[Dict]:
    return data_loader.get_hospitals(city)


def get_hospital_by_id(hospital_id: str) -> Optional[Dict]:
    return data_loader.get_hospital_by_id(hospital_id)


def get_procedures(category: Optional[str] = None) -> List[Dict]:
    return data_loader.get_procedures(category)


def get_procedure_by_name(name: str) -> Optional[Dict]:
    return data_loader.get_procedure_by_name(name)


def get_schemes() -> List[Dict]:
    return data_loader.get_schemes()


def get_bis_standards() -> Dict:
    return data_loader.get_bis_standards()


def search_hospitals_by_specialty(specialty: str, city: Optional[str] = None) -> List[Dict]:
    return data_loader.search_hospitals_by_specialty(specialty, city)


def search_hospitals_by_procedure(procedure: str, city: Optional[str] = None) -> List[Dict]:
    return data_loader.search_hospitals_by_procedure(procedure, city)


def get_hospitals_with_insurance(insurance_company: str, city: Optional[str] = None) -> List[Dict]:
    return data_loader.get_hospitals_with_insurance(insurance_company, city)
