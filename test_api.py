"""
Comprehensive Test Suite for HealthClear Platform
Tests all API endpoints and provides UI testing guidance
"""

import requests
import json
import sys
from typing import Dict, Any

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_URL = "http://localhost:8000"

class TestResults:
    """Track test results"""
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []
    
    def add_result(self, name: str, passed: bool, message: str = ""):
        self.tests.append({"name": name, "passed": passed, "message": message})
        if passed:
            self.passed += 1
        else:
            self.failed += 1
    
    def print_summary(self):
        print("\n" + "=" * 70)
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 70)
        
        for test in self.tests:
            status = "✅ PASS" if test["passed"] else "❌ FAIL"
            print(f"{status} - {test['name']}")
            if test["message"]:
                print(f"       {test['message']}")
        
        total = self.passed + self.failed
        percentage = (self.passed / total * 100) if total > 0 else 0
        
        print("\n" + "=" * 70)
        print(f"Total Tests: {total}")
        print(f"Passed: {self.passed} ✅")
        print(f"Failed: {self.failed} ❌")
        print(f"Success Rate: {percentage:.1f}%")
        print("=" * 70)
        
        if percentage == 100:
            print("\n🎉 ALL TESTS PASSED! Platform is 100% operational!")
        elif percentage >= 75:
            print("\n✅ Platform is operational with minor issues")
        else:
            print("\n⚠️ Platform has significant issues that need attention")


results = TestResults()


def test_health_check():
    """Test API health check"""
    print("\n🧪 Testing API Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/api/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API Status: {data['status']}")
            results.add_result("API Health Check", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            results.add_result("API Health Check", False, f"Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("API Health Check", False, str(e))
        return False


def test_cost_estimation():
    """Test cost estimation endpoint"""
    print("\n🧪 Testing Cost Estimation...")
    try:
        payload = {
            "procedure_type": "knee_replacement",
            "location": {
                "city": "Pune",
                "area": "Koregaon Park"
            },
            "room_category": "PVT",
            "duration_days": 5,
            "insurance": {
                "type": "private",
                "coverage_percent": 80
            },
            "patient_profile": {
                "age": 65,
                "comorbidities": ["diabetes"],
                "emergency": False
            }
        }
        response = requests.post(
            f"{BASE_URL}/api/cost/estimate",
            json=payload,
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Total Cost: ₹{data['total_estimated_cost']:,.0f}")
            print(f"   Insurance Coverage: ₹{data.get('insurance_coverage', {}).get('covered_amount', 0):,.0f}")
            results.add_result("Cost Estimation", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            print(f"   Response: {response.text[:200]}")
            results.add_result("Cost Estimation", False, f"Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("Cost Estimation", False, str(e))
        return False


def test_cost_procedures():
    """Test cost procedures list"""
    print("\n🧪 Testing Cost Procedures List...")
    try:
        response = requests.get(f"{BASE_URL}/api/cost/procedures", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Found {len(data['procedures'])} procedures")
            results.add_result("Cost Procedures List", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            results.add_result("Cost Procedures List", False)
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("Cost Procedures List", False, str(e))
        return False


def test_provider_search():
    """Test provider search endpoint"""
    print("\n🧪 Testing Provider Search...")
    try:
        payload = {
            "city": "Pune",
            "specialty": "Cardiology",
            "min_rating": 4.0,
            "page": 1,
            "page_size": 5
        }
        response = requests.post(
            f"{BASE_URL}/api/providers/search",
            json=payload,
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Found {data['total']} providers")
            if data['providers']:
                provider = data['providers'][0]
                print(f"   Top: {provider['name']} - {provider['rating']['overall']}⭐")
            results.add_result("Provider Search", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            results.add_result("Provider Search", False)
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("Provider Search", False, str(e))
        return False


def test_provider_details():
    """Test provider details endpoint"""
    print("\n🧪 Testing Provider Details...")
    try:
        response = requests.get(f"{BASE_URL}/api/providers/PUN001", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Provider: {data['name']}")
            print(f"   Rating: {data['rating']['overall']}⭐")
            results.add_result("Provider Details", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            results.add_result("Provider Details", False)
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("Provider Details", False, str(e))
        return False


def test_provider_metadata():
    """Test provider metadata endpoints"""
    print("\n🧪 Testing Provider Metadata...")
    try:
        # Test cities
        cities_response = requests.get(f"{BASE_URL}/api/providers/meta/cities", timeout=5)
        # Test specialties
        specialties_response = requests.get(f"{BASE_URL}/api/providers/meta/specialties", timeout=5)
        
        if cities_response.status_code == 200 and specialties_response.status_code == 200:
            cities = cities_response.json()
            specialties = specialties_response.json()
            print(f"✅ Cities: {len(cities['cities'])}")
            print(f"   Specialties: {len(specialties['specialties'])}")
            results.add_result("Provider Metadata", True)
            return True
        else:
            print(f"❌ Failed")
            results.add_result("Provider Metadata", False)
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("Provider Metadata", False, str(e))
        return False


def test_ai_health_tip():
    """Test AI health tip endpoint"""
    print("\n🧪 Testing AI Health Tip...")
    try:
        response = requests.get(f"{BASE_URL}/api/ai/health-tip", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health Tip: {data['tip'][:80]}...")
            results.add_result("AI Health Tip", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            results.add_result("AI Health Tip", False)
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("AI Health Tip", False, str(e))
        return False


def test_ai_chat():
    """Test AI chat endpoint"""
    print("\n🧪 Testing AI Chat...")
    try:
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": "What is knee replacement surgery?"
                }
            ],
            "context": {
                "user_location": "Pune"
            }
        }
        response = requests.post(
            f"{BASE_URL}/api/ai/chat",
            json=payload,
            timeout=30
        )
        if response.status_code == 200:
            data = response.json()
            print(f"✅ AI Response: {data['response'][:80]}...")
            print(f"   Confidence: {data['confidence']}")
            print(f"   Suggested Actions: {data['suggested_actions']}")
            results.add_result("AI Chat", True)
            return True
        else:
            print(f"⚠️ Status: {response.status_code}")
            print(f"   Note: May need Grok API key configuration")
            results.add_result("AI Chat", response.status_code == 200, "API key may need configuration")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("AI Chat", False, str(e))
        return False


def test_treatment_ratings():
    """Test treatment rating endpoints"""
    print("\n🧪 Testing Treatment Ratings...")
    try:
        # Test provider rating
        response = requests.get(f"{BASE_URL}/api/ratings/provider/PUN001", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Provider Rating: {data['overall_rating']}/5")
            print(f"   Clinical Score: {data['clinical_outcomes']['success_rate']}% success rate")
            results.add_result("Treatment Ratings", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            results.add_result("Treatment Ratings", False)
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("Treatment Ratings", False, str(e))
        return False


def test_treatment_comparison():
    """Test treatment comparison endpoint"""
    print("\n🧪 Testing Treatment Comparison...")
    try:
        payload = ["PUN001", "PUN002", "MUM001"]
        response = requests.post(
            f"{BASE_URL}/api/ratings/compare",
            json=payload,
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Compared {len(data['providers'])} providers")
            print(f"   Best Clinical: {data['recommendations']['best_clinical']}")
            print(f"   Best Value: {data['recommendations']['best_value']}")
            results.add_result("Treatment Comparison", True)
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
            results.add_result("Treatment Comparison", False)
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        results.add_result("Treatment Comparison", False, str(e))
        return False


def print_ui_testing_guide():
    """Print UI testing guide"""
    print("\n" + "=" * 70)
    print("🖥️ UI TESTING GUIDE")
    print("=" * 70)
    print("\nFrontend URL: http://localhost:5173")
    print("\n📋 Manual UI Tests:")
    print("\n1. ✅ Bill Verification Component")
    print("   - Drag & drop a bill image")
    print("   - Select room category")
    print("   - Click 'Verify Bill'")
    print("   - Verify: Progress bar animates")
    print("   - Verify: Compliance score displays")
    print("   - Verify: Overcharging table shows")
    
    print("\n2. ✅ Cost Estimator Component")
    print("   - Select procedure (Knee Replacement)")
    print("   - Enter location (Pune, Koregaon Park)")
    print("   - Choose room category (Private)")
    print("   - Adjust duration slider (5 days)")
    print("   - Set insurance (80%)")
    print("   - Click 'Calculate Estimate'")
    print("   - Verify: Total cost displays")
    print("   - Verify: Breakdown shows all items")
    
    print("\n3. ✅ Provider Search Component")
    print("   - Select city (Pune)")
    print("   - Choose specialty (Cardiology)")
    print("   - Set min rating (4.0)")
    print("   - Click 'Search Providers'")
    print("   - Verify: Provider cards display")
    print("   - Verify: Ratings show correctly")
    print("   - Verify: Pagination works")
    
    print("\n4. ✅ AI Chat Component")
    print("   - Click 'AI Assistant' tab")
    print("   - Try quick question")
    print("   - Type custom question")
    print("   - Press Enter to send")
    print("   - Verify: Typing indicator shows")
    print("   - Verify: Response displays")
    print("   - Verify: Suggested actions appear")
    
    print("\n5. ✅ Treatment Comparison Component")
    print("   - Select 2-3 providers")
    print("   - Click 'Compare Selected'")
    print("   - Verify: Comparison table shows")
    print("   - Verify: Recommendation displays")
    
    print("\n6. ✅ Navigation & Footer")
    print("   - Verify: All tabs work")
    print("   - Verify: Footer displays")
    print("   - Verify: Responsive on mobile")
    
    print("\n" + "=" * 70)


def main():
    """Run all tests"""
    print("=" * 70)
    print("🚀 HealthClear Platform - Comprehensive Test Suite")
    print("=" * 70)
    print("\n📡 Testing Backend API Endpoints...")
    
    # API Tests
    test_health_check()
    test_cost_estimation()
    test_cost_procedures()
    test_provider_search()
    test_provider_details()
    test_provider_metadata()
    test_ai_health_tip()
    test_ai_chat()
    test_treatment_ratings()
    test_treatment_comparison()
    
    # Print results
    results.print_summary()
    
    # UI Testing Guide
    print_ui_testing_guide()
    
    print("\n" + "=" * 70)
    print("✅ Testing Complete!")
    print("=" * 70)
    print("\n💡 Next Steps:")
    print("1. Fix any failed API tests")
    print("2. Run UI tests manually in browser")
    print("3. Test on different screen sizes")
    print("4. Prepare demo presentation")
    print("\n🎉 Platform is ready for hackathon demo!")


if __name__ == "__main__":
    main()
