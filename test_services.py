"""
Simple test script for backend services (no Unicode)
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

print("=" * 60)
print("TESTING HEALTHCLEAR BACKEND SERVICES")
print("=" * 60)

# Test 1: Data Loader
print("\n[TEST 1] Data Loader")
print("-" * 60)
try:
    from app.data_loader import data_loader
    hospitals = data_loader.get_hospitals()
    print(f"[OK] Loaded {len(hospitals)} hospitals")
    pune_hospitals = data_loader.get_hospitals("Pune")
    mumbai_hospitals = data_loader.get_hospitals("Mumbai")
    print(f"[OK] Pune: {len(pune_hospitals)}, Mumbai: {len(mumbai_hospitals)}")
    procedures = data_loader.get_procedures()
    print(f"[OK] Loaded {len(procedures)} procedures")
    schemes = data_loader.get_schemes()
    print(f"[OK] Loaded {len(schemes)} schemes")
    print("[PASS] Data Loader")
except Exception as e:
    print(f"[FAIL] Data Loader: {e}")

# Test 2: Provider Search
print("\n[TEST 2] Provider Search Service")
print("-" * 60)
try:
    from app.services.provider_search_service import provider_search_service, ProviderSearchRequest
    request = ProviderSearchRequest(city="Pune", specialty="Cardiology", min_rating=4.5, limit=5)
    result = provider_search_service.search_providers(request)
    print(f"[OK] Found {result['total_found']} hospitals")
    print(f"[OK] Top: {result['providers'][0]['name']}")
    print("[PASS] Provider Search")
except Exception as e:
    print(f"[FAIL] Provider Search: {e}")

# Test 3: Cost Estimation
print("\n[TEST 3] Cost Estimation Service")
print("-" * 60)
try:
    from app.services.cost_estimation_service import cost_estimation_service, CostEstimationRequest
    request = CostEstimationRequest(procedure="Knee Replacement", city="Pune", room_type="semi_private")
    result = cost_estimation_service.estimate_cost(request)
    print(f"[OK] Estimated cost: Rs.{result['estimated_cost']:,}")
    print(f"[OK] Range: Rs.{result['cost_range']['min']:,} - Rs.{result['cost_range']['max']:,}")
    print("[PASS] Cost Estimation")
except Exception as e:
    print(f"[FAIL] Cost Estimation: {e}")

# Test 4: Bill Verification
print("\n[TEST 4] Bill Verification Service")
print("-" * 60)
try:
    from app.services.bill_verification_service import bill_verification_service, BillVerificationRequest, BillItem
    request = BillVerificationRequest(
        hospital_name="Test Hospital", city="Pune",
        items=[
            BillItem(name="Room Charges", quantity=3, unit_price=8000, total=24000),
            BillItem(name="CT Scan", quantity=1, unit_price=5000, total=5000)
        ],
        total_billed=29000
    )
    result = bill_verification_service.verify_bill(request)
    print(f"[OK] Billed: Rs.{result['total_billed']:,}, Fair: Rs.{result['fair_estimate']:,}")
    print(f"[OK] Status: {result['overall_status']}")
    print("[PASS] Bill Verification")
except Exception as e:
    print(f"[FAIL] Bill Verification: {e}")

# Test 5: Government Schemes
print("\n[TEST 5] Government Scheme Service")
print("-" * 60)
try:
    from app.services.government_scheme_service import government_scheme_service, SchemeMatchRequest
    request = SchemeMatchRequest(age=45, income_level="BPL", location="Maharashtra", treatment_cost=200000)
    result = government_scheme_service.suggest_schemes(request)
    print(f"[OK] Eligible schemes: {result['total_eligible']}")
    if result['eligible_schemes']:
        top = result['eligible_schemes'][0]
        print(f"[OK] Top: {top['name']} - Rs.{top['estimated_benefit']:,}")
    print("[PASS] Government Schemes")
except Exception as e:
    print(f"[FAIL] Government Schemes: {e}")

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED!")
print("=" * 60)
