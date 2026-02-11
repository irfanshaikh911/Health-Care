"""
Test script for backend services
"""

import sys
import os

# Add parent directory to path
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
    print(f"[OK] Pune: {len(pune_hospitals)} hospitals")
    print(f"[OK] Mumbai: {len(mumbai_hospitals)} hospitals")
    
    procedures = data_loader.get_procedures()
    print(f"[OK] Loaded {len(procedures)} procedures")
    
    schemes = data_loader.get_schemes()
    print(f"[OK] Loaded {len(schemes)} government schemes")
    
    print("[OK] Data Loader: PASSED")
except Exception as e:
    print(f"[FAIL] Data Loader: FAILED - {e}")

# Test 2: Provider Search Service
print("\n[TEST 2] Provider Search Service")
print("-" * 60)
try:
    from app.services.provider_search_service import (
        provider_search_service,
        ProviderSearchRequest
    )
    
    # Test search
    request = ProviderSearchRequest(
        city="Pune",
        specialty="Cardiology",
        min_rating=4.5,
        sort_by="rating",
        limit=5
    )
    
    result = provider_search_service.search_providers(request)
    print(f"✓ Found {result['total_found']} hospitals")
    print(f"✓ Top hospital: {result['providers'][0]['name']}")
    print(f"✓ AI Recommendation: {result['ai_recommendation'][:80]}...")
    print("✓ Provider Search: PASSED")
except Exception as e:
    print(f"✗ Provider Search: FAILED - {e}")
    import traceback
    traceback.print_exc()

# Test 3: Cost Estimation Service
print("\n[TEST 3] Cost Estimation Service")
print("-" * 60)
try:
    from app.services.cost_estimation_service import (
        cost_estimation_service,
        CostEstimationRequest
    )
    
    request = CostEstimationRequest(
        procedure="Knee Replacement",
        city="Pune",
        room_type="semi_private",
        insurance="Star Health"
    )
    
    result = cost_estimation_service.estimate_cost(request)
    print(f"✓ Estimated cost: ₹{result['estimated_cost']:,}")
    print(f"✓ Cost range: ₹{result['cost_range']['min']:,} - ₹{result['cost_range']['max']:,}")
    print(f"✓ Hospitals found: {result['total_hospitals_found']}")
    if result.get('insurance_coverage'):
        print(f"✓ Insurance coverage: {result['insurance_coverage']['coverage_percentage']}%")
    print("✓ Cost Estimation: PASSED")
except Exception as e:
    print(f"✗ Cost Estimation: FAILED - {e}")
    import traceback
    traceback.print_exc()

# Test 4: Bill Verification Service
print("\n[TEST 4] Bill Verification Service")
print("-" * 60)
try:
    from app.services.bill_verification_service import (
        bill_verification_service,
        BillVerificationRequest,
        BillItem
    )
    
    request = BillVerificationRequest(
        hospital_name="Test Hospital",
        city="Pune",
        items=[
            BillItem(name="Room Charges (Private)", quantity=3, unit_price=8000, total=24000),
            BillItem(name="CT Scan", quantity=1, unit_price=5000, total=5000),
            BillItem(name="Blood Test", quantity=1, unit_price=800, total=800)
        ],
        total_billed=29800,
        procedure="Appendectomy"
    )
    
    result = bill_verification_service.verify_bill(request)
    print(f"✓ Total billed: ₹{result['total_billed']:,}")
    print(f"✓ Fair estimate: ₹{result['fair_estimate']:,}")
    print(f"✓ Potential savings: ₹{result['potential_savings']:,}")
    print(f"✓ Status: {result['overall_status']}")
    print("✓ Bill Verification: PASSED")
except Exception as e:
    print(f"✗ Bill Verification: FAILED - {e}")
    import traceback
    traceback.print_exc()

# Test 5: Government Scheme Service
print("\n[TEST 5] Government Scheme Service")
print("-" * 60)
try:
    from app.services.government_scheme_service import (
        government_scheme_service,
        SchemeMatchRequest
    )
    
    request = SchemeMatchRequest(
        age=45,
        income_level="BPL",
        location="Maharashtra",
        treatment_cost=200000,
        employment_status="Unemployed"
    )
    
    result = government_scheme_service.suggest_schemes(request)
    print(f"✓ Eligible schemes: {result['total_eligible']}")
    if result['eligible_schemes']:
        top_scheme = result['eligible_schemes'][0]
        print(f"✓ Top scheme: {top_scheme['name']}")
        print(f"✓ Coverage: ₹{top_scheme['estimated_benefit']:,} ({top_scheme['coverage_percentage']}%)")
    print("✓ Government Scheme: PASSED")
except Exception as e:
    print(f"✗ Government Scheme: FAILED - {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED!")
print("=" * 60)

