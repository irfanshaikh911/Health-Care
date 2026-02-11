"""
Test script for new intelligent features
"""
# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import requests
import json

BASE_URL = "http://localhost:8000"

def test_symptom_analysis():
    """Test symptom analysis endpoint"""
    print("\n" + "="*60)
    print("Testing Symptom Analysis")
    print("="*60)
    
    data = {
        "treatment": "Knee Replacement",
        "symptoms": "Severe knee pain, difficulty walking, swelling",
        "duration": "More than 6 months",
        "previous_treatment": "Yes - Physical Therapy"
    }
    
    response = requests.post(f"{BASE_URL}/api/ai/analyze-symptoms", json=data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ SUCCESS")
        print(f"Summary: {result['summary']}")
        print(f"Surgery Required: {result['surgery_required']}")
        print(f"Estimated Days: {result['estimated_days']}")
        print(f"Urgency: {result['urgency']}")
        print(f"Recommendations: {', '.join(result['recommendations'][:2])}")
    else:
        print(f"❌ FAILED: {response.text}")

def test_bill_summarization():
    """Test bill summarization endpoint"""
    print("\n" + "="*60)
    print("Testing Bill Summarization")
    print("="*60)
    
    data = {
        "bill_id": "BILL123"
    }
    
    response = requests.post(f"{BASE_URL}/api/ai/summarize-bill", json=data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ SUCCESS")
        print(f"Summary: {result['plain_language_summary'][:150]}...")
        print(f"Key Findings: {len(result['key_findings'])} findings")
        print(f"Unusual Charges: {len(result['unusual_charges'])} detected")
    else:
        print(f"❌ FAILED: {response.text}")

def test_government_schemes():
    """Test government scheme suggestions"""
    print("\n" + "="*60)
    print("Testing Government Scheme Suggestions")
    print("="*60)
    
    data = {
        "age": 45,
        "income_level": "middle",
        "location": "Pune",
        "treatment_type": "Knee Replacement",
        "estimated_cost": 500000
    }
    
    response = requests.post(f"{BASE_URL}/api/schemes/suggest", json=data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ SUCCESS")
        print(f"Found {len(result)} applicable schemes:")
        for scheme in result:
            print(f"\n  • {scheme['name']}")
            print(f"    Max Coverage: ₹{scheme['max_coverage']:,}")
            print(f"    Estimated Benefit: ₹{scheme['estimated_benefit']:,} ({scheme['coverage_percentage']}%)")
    else:
        print(f"❌ FAILED: {response.text}")

def test_all_schemes():
    """Test get all schemes endpoint"""
    print("\n" + "="*60)
    print("Testing Get All Schemes")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/api/schemes/all")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ SUCCESS")
        print(f"Total Schemes Available: {len(result)}")
        for scheme in result:
            print(f"  • {scheme['name']} - Max Coverage: ₹{scheme['max_coverage']:,}")
    else:
        print(f"❌ FAILED: {response.text}")

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("HealthClear Platform - New Features Test Suite")
    print("="*60)
    
    try:
        # Test health check first
        response = requests.get(f"{BASE_URL}/api/health")
        if response.status_code == 200:
            print("✅ Backend is running")
        else:
            print("❌ Backend health check failed")
            return
        
        # Run tests
        test_symptom_analysis()
        test_bill_summarization()
        test_government_schemes()
        test_all_schemes()
        
        print("\n" + "="*60)
        print("Test Suite Complete!")
        print("="*60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to backend")
        print("Make sure the backend is running on http://localhost:8000")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")

if __name__ == "__main__":
    main()
