"""
Test API endpoints with HTTP requests
"""

import requests
import json

BASE_URL = "http://localhost:8000"

print("=" * 60)
print("TESTING HEALTHCLEAR API ENDPOINTS")
print("=" * 60)

# Test 1: Health Check
print("\n[TEST 1] Health Check")
print("-" * 60)
try:
    response = requests.get(f"{BASE_URL}/api/health", timeout=5)
    if response.status_code == 200:
        print(f"[OK] Server is healthy: {response.json()['status']}")
    else:
        print(f"[FAIL] Health check failed: {response.status_code}")
except Exception as e:
    print(f"[FAIL] Cannot connect to server: {e}")
    print("Make sure backend is running on port 8000")
    exit(1)

# Test 2: Provider Search
print("\n[TEST 2] Provider Search API")
print("-" * 60)
try:
    payload = {
        "city": "Pune",
        "specialty": "Cardiology",
        "min_rating": 4.5,
        "sort_by": "rating",
        "limit": 5
    }
    response = requests.post(f"{BASE_URL}/api/providers/search", json=payload, timeout=10)
    if response.status_code == 200:
        data = response.json()['data']
        print(f"[OK] Found {data['total_found']} hospitals")
        if data['providers']:
            print(f"[OK] Top hospital: {data['providers'][0]['name']}")
            print(f"[OK] Quality score: {data['providers'][0].get('quality_score', 'N/A')}")
    else:
        print(f"[FAIL] Status code: {response.status_code}")
        print(f"Response: {response.text}")
except Exception as e:
    print(f"[FAIL] Error: {e}")

# Test 3: Cost Estimation
print("\n[TEST 3] Cost Estimation API")
print("-" * 60)
try:
    payload = {
        "procedure": "Knee Replacement",
        "city": "Pune",
        "room_type": "semi_private",
        "insurance": "Star Health"
    }
    response = requests.post(f"{BASE_URL}/api/cost/estimate", json=payload, timeout=10)
    if response.status_code == 200:
        data = response.json()['data']
        print(f"[OK] Estimated cost: Rs.{data['estimated_cost']:,}")
        print(f"[OK] Hospitals found: {data['total_hospitals_found']}")
        if data.get('insurance_coverage'):
            print(f"[OK] Insurance coverage: {data['insurance_coverage']['coverage_percentage']}%")
    else:
        print(f"[FAIL] Status code: {response.status_code}")
        print(f"Response: {response.text}")
except Exception as e:
    print(f"[FAIL] Error: {e}")

# Test 4: Bill Verification
print("\n[TEST 4] Bill Verification API")
print("-" * 60)
try:
    payload = {
        "hospital_name": "Test Hospital",
        "city": "Pune",
        "items": [
            {"name": "Room Charges", "quantity": 3, "unit_price": 8000, "total": 24000},
            {"name": "CT Scan", "quantity": 1, "unit_price": 5000, "total": 5000}
        ],
        "total_billed": 29000,
        "procedure": "Appendectomy"
    }
    response = requests.post(f"{BASE_URL}/api/bills/verify", json=payload, timeout=10)
    if response.status_code == 200:
        data = response.json()['data']
        print(f"[OK] Total billed: Rs.{data['total_billed']:,}")
        print(f"[OK] Fair estimate: Rs.{data['fair_estimate']:,}")
        print(f"[OK] Potential savings: Rs.{data['potential_savings']:,}")
        print(f"[OK] Status: {data['overall_status']}")
    else:
        print(f"[FAIL] Status code: {response.status_code}")
        print(f"Response: {response.text}")
except Exception as e:
    print(f"[FAIL] Error: {e}")

# Test 5: Government Schemes
print("\n[TEST 5] Government Schemes API")
print("-" * 60)
try:
    payload = {
        "age": 45,
        "income_level": "BPL",
        "location": "Maharashtra",
        "treatment_cost": 200000
    }
    response = requests.post(f"{BASE_URL}/api/schemes/suggest", json=payload, timeout=10)
    if response.status_code == 200:
        data = response.json()['data']
        print(f"[OK] Eligible schemes: {data['total_eligible']}")
        if data['eligible_schemes']:
            top = data['eligible_schemes'][0]
            print(f"[OK] Top scheme: {top['name']}")
            print(f"[OK] Coverage: Rs.{top['estimated_benefit']:,} ({top['coverage_percentage']}%)")
    else:
        print(f"[FAIL] Status code: {response.status_code}")
        print(f"Response: {response.text}")
except Exception as e:
    print(f"[FAIL] Error: {e}")

# Test 6: Helper Endpoints
print("\n[TEST 6] Helper Endpoints")
print("-" * 60)
try:
    # Cities
    response = requests.get(f"{BASE_URL}/api/providers/cities", timeout=5)
    if response.status_code == 200:
        cities = response.json()['data']['cities']
        print(f"[OK] Cities: {', '.join(cities)}")
    
    # Specialties
    response = requests.get(f"{BASE_URL}/api/providers/specialties", timeout=5)
    if response.status_code == 200:
        count = response.json()['data']['total']
        print(f"[OK] Specialties: {count} available")
    
    # Procedures
    response = requests.get(f"{BASE_URL}/api/cost/procedures", timeout=5)
    if response.status_code == 200:
        count = response.json()['data']['total']
        print(f"[OK] Procedures: {count} available")
except Exception as e:
    print(f"[FAIL] Error: {e}")

print("\n" + "=" * 60)
print("API TESTING COMPLETED!")
print("=" * 60)
