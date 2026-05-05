"""Backend API tests for Patient Understanding Engine.

Tests all endpoints with focus on:
- Sample prescriptions (NO LLM calls - safest)
- GET endpoints (health, languages, samples, prescriptions)
- Validation errors (400 responses)
- LLM endpoints (analyze, translate, chat) - accept 429 as valid
"""
import requests
import sys
import json
from datetime import datetime

# Public endpoint from frontend/.env
BASE_URL = "https://health-simple-6.preview.emergentagent.com/api"

class APITester:
    def __init__(self):
        self.base_url = BASE_URL
        self.tests_run = 0
        self.tests_passed = 0
        self.tests_failed = 0
        self.failures = []
        
    def test(self, name, method, endpoint, expected_status, data=None, accept_429=False):
        """Run a single API test"""
        url = f"{self.base_url}{endpoint}"
        headers = {'Content-Type': 'application/json'}
        
        self.tests_run += 1
        print(f"\n{'='*60}")
        print(f"TEST {self.tests_run}: {name}")
        print(f"{'='*60}")
        print(f"Method: {method} {endpoint}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=30)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=30)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers, timeout=30)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            print(f"Status: {response.status_code}")
            
            # Check if 429 is acceptable
            if accept_429 and response.status_code == 429:
                self.tests_passed += 1
                print(f"✅ PASSED - Got 429 (quota exhausted) which is acceptable for LLM endpoints")
                try:
                    print(f"Response: {response.json()}")
                except:
                    print(f"Response text: {response.text[:200]}")
                return True, response
            
            # Check expected status
            if response.status_code == expected_status:
                self.tests_passed += 1
                print(f"✅ PASSED - Status {response.status_code} as expected")
                try:
                    resp_json = response.json()
                    print(f"Response preview: {json.dumps(resp_json, indent=2)[:300]}...")
                except:
                    print(f"Response text: {response.text[:200]}")
                return True, response
            else:
                self.tests_failed += 1
                self.failures.append({
                    'test': name,
                    'expected': expected_status,
                    'got': response.status_code,
                    'endpoint': endpoint
                })
                print(f"❌ FAILED - Expected {expected_status}, got {response.status_code}")
                try:
                    print(f"Response: {response.json()}")
                except:
                    print(f"Response text: {response.text[:200]}")
                return False, response
                
        except requests.exceptions.Timeout:
            self.tests_failed += 1
            self.failures.append({
                'test': name,
                'error': 'Timeout after 30s',
                'endpoint': endpoint
            })
            print(f"❌ FAILED - Request timeout")
            return False, None
        except Exception as e:
            self.tests_failed += 1
            self.failures.append({
                'test': name,
                'error': str(e),
                'endpoint': endpoint
            })
            print(f"❌ FAILED - Error: {str(e)}")
            return False, None
    
    def print_summary(self):
        """Print test summary"""
        print(f"\n{'='*60}")
        print(f"TEST SUMMARY")
        print(f"{'='*60}")
        print(f"Total tests: {self.tests_run}")
        print(f"Passed: {self.tests_passed} ({self.tests_passed/self.tests_run*100:.1f}%)")
        print(f"Failed: {self.tests_failed} ({self.tests_failed/self.tests_run*100:.1f}%)")
        
        if self.failures:
            print(f"\n{'='*60}")
            print(f"FAILURES:")
            print(f"{'='*60}")
            for i, f in enumerate(self.failures, 1):
                print(f"\n{i}. {f.get('test', 'Unknown')}")
                print(f"   Endpoint: {f.get('endpoint', 'Unknown')}")
                if 'expected' in f:
                    print(f"   Expected: {f['expected']}, Got: {f['got']}")
                if 'error' in f:
                    print(f"   Error: {f['error']}")
        
        return self.tests_failed == 0


def main():
    tester = APITester()
    
    print(f"\n{'#'*60}")
    print(f"# BACKEND API TESTS - Patient Understanding Engine")
    print(f"# Base URL: {BASE_URL}")
    print(f"# Time: {datetime.now().isoformat()}")
    print(f"{'#'*60}\n")
    
    # ========================================
    # BASIC ENDPOINTS (NO LLM)
    # ========================================
    
    # Test 1: Health check
    success, resp = tester.test(
        "Health check",
        "GET",
        "/health",
        200
    )
    if success:
        data = resp.json()
        assert data.get('status') == 'ok', "Health status should be 'ok'"
        assert 'time' in data, "Health response should include time"
    
    # Test 2: Languages list
    success, resp = tester.test(
        "Get languages list",
        "GET",
        "/languages",
        200
    )
    if success:
        data = resp.json()
        langs = data.get('languages', [])
        assert len(langs) == 10, f"Should have 10 languages, got {len(langs)}"
        # Check for native script names
        lang_codes = [l['code'] for l in langs]
        assert 'hi' in lang_codes, "Should include Hindi"
        assert 'ta' in lang_codes, "Should include Tamil"
        # Check native script
        hi_lang = next((l for l in langs if l['code'] == 'hi'), None)
        assert hi_lang and 'native' in hi_lang, "Hindi should have native script name"
        print(f"   ✓ Found 10 languages with native scripts")
    
    # Test 3: Samples list
    success, resp = tester.test(
        "Get samples list",
        "GET",
        "/samples",
        200
    )
    if success:
        data = resp.json()
        items = data.get('items', [])
        assert len(items) == 3, f"Should have 3 samples, got {len(items)}"
        # Check sample structure
        for item in items:
            assert 'id' in item, "Sample should have id"
            assert 'title' in item, "Sample should have title"
            assert 'medicine_count' in item, "Sample should have medicine_count"
            assert 'risk_count' in item, "Sample should have risk_count"
        print(f"   ✓ Found 3 samples with correct structure")
    
    # Test 4: Get sample-diabetes-bp
    success, resp = tester.test(
        "Get sample-diabetes-bp prescription",
        "GET",
        "/prescriptions/sample-diabetes-bp",
        200
    )
    if success:
        data = resp.json()
        assert data.get('id') == 'sample-diabetes-bp', "ID should match"
        assert data.get('is_sample') == True, "Should be marked as sample"
        analysis = data.get('analysis', {})
        assert 'medicines' in analysis, "Should have medicines"
        assert 'risks' in analysis, "Should have risks"
        meds = analysis.get('medicines', [])
        risks = analysis.get('risks', [])
        assert len(meds) >= 6, f"Should have >=6 medicines, got {len(meds)}"
        assert len(risks) >= 3, f"Should have >=3 risks, got {len(risks)}"
        # Check translations
        translations = data.get('translations', {})
        assert 'en' in translations, "Should have English translation cached"
        print(f"   ✓ Found {len(meds)} medicines, {len(risks)} risks")
    
    # Test 5: Get sample-fever-cough
    success, resp = tester.test(
        "Get sample-fever-cough prescription",
        "GET",
        "/prescriptions/sample-fever-cough",
        200
    )
    if success:
        data = resp.json()
        analysis = data.get('analysis', {})
        meds = analysis.get('medicines', [])
        assert len(meds) == 4, f"Should have 4 medicines, got {len(meds)}"
        # Check for Azithromycin
        med_names = [m.get('name', '').lower() for m in meds]
        assert any('azithromycin' in name for name in med_names), "Should include Azithromycin"
        print(f"   ✓ Found 4 medicines including Azithromycin")
    
    # Test 6: Get sample-pediatric-cold
    success, resp = tester.test(
        "Get sample-pediatric-cold prescription",
        "GET",
        "/prescriptions/sample-pediatric-cold",
        200
    )
    if success:
        data = resp.json()
        analysis = data.get('analysis', {})
        meds = analysis.get('medicines', [])
        assert len(meds) == 3, f"Should have 3 medicines, got {len(meds)}"
        print(f"   ✓ Found 3 medicines")
    
    # Test 7: List prescriptions (with samples)
    success, resp = tester.test(
        "List prescriptions (include samples)",
        "GET",
        "/prescriptions?include_samples=true",
        200
    )
    if success:
        data = resp.json()
        items = data.get('items', [])
        assert len(items) >= 3, f"Should have at least 3 items (samples), got {len(items)}"
        print(f"   ✓ Found {len(items)} prescriptions")
    
    # Test 8: List prescriptions (without samples)
    success, resp = tester.test(
        "List prescriptions (exclude samples)",
        "GET",
        "/prescriptions?include_samples=false",
        200
    )
    if success:
        data = resp.json()
        items = data.get('items', [])
        # Should have 0 or more user prescriptions
        print(f"   ✓ Found {len(items)} user prescriptions")
    
    # ========================================
    # VALIDATION ERRORS (NO LLM)
    # ========================================
    
    # Test 9: Analyze with no body (should fail)
    success, resp = tester.test(
        "Analyze with no body (should return 400)",
        "POST",
        "/prescriptions/analyze",
        400,
        data={}
    )
    
    # Test 10: Analyze with invalid language (should fail)
    success, resp = tester.test(
        "Analyze with invalid language (should return 400)",
        "POST",
        "/prescriptions/analyze",
        400,
        data={"text": "Tab. PARACETAMOL 500mg", "language": "invalid_lang"}
    )
    
    # Test 11: Delete sample (should fail)
    success, resp = tester.test(
        "Delete sample prescription (should return 400)",
        "DELETE",
        "/prescriptions/sample-diabetes-bp",
        400
    )
    
    # ========================================
    # LLM ENDPOINTS (ACCEPT 429)
    # ========================================
    
    # Test 12: Translate sample-diabetes-bp to Hindi
    # This may be cached (200) or quota exhausted (429)
    success, resp = tester.test(
        "Translate sample-diabetes-bp to Hindi (cached or 429 OK)",
        "POST",
        "/prescriptions/sample-diabetes-bp/translate",
        200,
        data={"language": "hi"},
        accept_429=True
    )
    if success and resp and resp.status_code == 200:
        data = resp.json()
        assert 'analysis' in data, "Should have analysis"
        assert data.get('language') == 'hi', "Language should be hi"
        if data.get('cached'):
            print(f"   ✓ Translation was cached (no LLM call)")
        else:
            print(f"   ✓ Translation generated (LLM call made)")
    
    # Test 13: Chat with sample-diabetes-bp
    # Accept 429 if quota exhausted
    success, resp = tester.test(
        "Chat with sample-diabetes-bp (200 or 429 OK)",
        "POST",
        "/prescriptions/sample-diabetes-bp/chat",
        200,
        data={"question": "Can I drink milk with these medicines?", "language": "en"},
        accept_429=True
    )
    if success and resp and resp.status_code == 200:
        data = resp.json()
        assert 'answer' in data, "Should have answer"
        answer = data.get('answer', '')
        # Check if answer mentions a medicine from the prescription
        print(f"   ✓ Got answer: {answer[:100]}...")
    
    # Test 14: Analyze text prescription
    # Accept 429 if quota exhausted
    success, resp = tester.test(
        "Analyze text prescription (200 or 429 OK)",
        "POST",
        "/prescriptions/analyze",
        200,
        data={"text": "Tab. PARACETAMOL 500mg 1-0-1 x 3 days", "language": "en"},
        accept_429=True
    )
    if success and resp and resp.status_code == 200:
        data = resp.json()
        assert 'id' in data, "Should have id"
        assert 'analysis' in data, "Should have analysis"
        print(f"   ✓ Created prescription with id: {data.get('id')}")
    
    # ========================================
    # SUMMARY
    # ========================================
    
    all_passed = tester.print_summary()
    
    # Return exit code
    if all_passed:
        print(f"\n✅ ALL TESTS PASSED!")
        return 0
    else:
        print(f"\n❌ SOME TESTS FAILED")
        return 1


if __name__ == "__main__":
    sys.exit(main())
