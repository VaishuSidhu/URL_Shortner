import requests
import json

BASE_URL = "http://localhost:5000"

def print_response(response, description):
    print(f"\n{'='*60}")
    print(f"Test: {description}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    print(f"Response Body:")
    print(json.dumps(response.json(), indent=2))


def test_health_check():
    response = requests.get(f"{BASE_URL}/health")
    print_response(response, "Health Check")
    return response.status_code == 200


def test_shorten_url(url):
    payload = {"url": url}
    response = requests.post(
        f"{BASE_URL}/shorten",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    print_response(response, f"Shorten URL: {url}")
    
    if response.status_code in [200, 201]:
        return response.json().get('short_code')
    return None


def test_redirect(short_code):
    response = requests.get(
        f"{BASE_URL}/{short_code}",
        allow_redirects=False
    )
    print(f"\n{'='*60}")
    print(f"Test: Redirect for short code: {short_code}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 302:
        print(f"Redirects to: {response.headers.get('Location')}")
    return response.status_code == 302


def test_invalid_url():
    payload = {"url": "not-a-valid-url"}
    response = requests.post(
        f"{BASE_URL}/shorten",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    print_response(response, "Invalid URL Test")
    return response.status_code == 400


def test_missing_url():
    payload = {}
    response = requests.post(
        f"{BASE_URL}/shorten",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    print_response(response, "Missing URL Test")
    return response.status_code == 400


def test_duplicate_url(url):
    print("\n" + "="*60)
    print("Test: Duplicate URL Handling")
    print("="*60)
    
    response1 = requests.post(
        f"{BASE_URL}/shorten",
        json={"url": url},
        headers={"Content-Type": "application/json"}
    )
    short_code1 = response1.json().get('short_code')
    
    response2 = requests.post(
        f"{BASE_URL}/shorten",
        json={"url": url},
        headers={"Content-Type": "application/json"}
    )
    short_code2 = response2.json().get('short_code')
    
    print(f"First request short code: {short_code1}")
    print(f"Second request short code: {short_code2}")
    print(f"Same short code returned: {short_code1 == short_code2}")
    
    return short_code1 == short_code2


def test_invalid_short_code():
    response = requests.get(f"{BASE_URL}/INVALID123")
    print_response(response, "Invalid Short Code Test")
    return response.status_code == 404


def run_all_tests():
    print("\n" + "="*60)
    print("URL SHORTENER API - TEST SUITE")
    print("="*60)
    print(f"Testing API at: {BASE_URL}")
    
    results = []
    
    try:
        results.append(("Health Check", test_health_check()))
        
        short_code = test_shorten_url("https://www.google.com")
        results.append(("Shorten Valid URL", short_code is not None))
        
        if short_code:
            results.append(("Redirect", test_redirect(short_code)))
        
        results.append(("Invalid URL Handling", test_invalid_url()))
        results.append(("Missing URL Handling", test_missing_url()))
        results.append(("Duplicate URL Handling", test_duplicate_url("https://www.github.com")))
        results.append(("Invalid Short Code", test_invalid_short_code()))
        
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        for test_name, passed in results:
            status = "✅ PASSED" if passed else "❌ FAILED"
            print(f"{test_name}: {status}")
        
        total_tests = len(results)
        passed_tests = sum(1 for _, passed in results if passed)
        print(f"\nTotal: {passed_tests}/{total_tests} tests passed")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to the server.")
        print("Make sure the Flask server is running at", BASE_URL)
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")


if __name__ == "__main__":
    run_all_tests()
