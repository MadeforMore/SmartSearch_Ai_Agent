"""
Test script for the AI Service Recommendation API
Run this after starting the server to verify everything works
"""
import requests
import json
import time

BASE_URL = "http://localhost:8000"


def print_section(title):
    """Print formatted section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)


def test_health_check():
    """Test 1: Health check endpoint"""
    print_section("Test 1: Health Check")
    
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_search(query, top_n=5):
    """Test search endpoint with a query"""
    print_section(f"Search Test: '{query}'")
    
    try:
        response = requests.get(
            f"{BASE_URL}/search",
            params={"service": query, "top_n": top_n}
        )
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"\nQuery: {data['query']}")
            print(f"Normalized: {data['normalized_query']}")
            print(f"Total Matches: {data['total_matches']}")
            print(f"\nTop {len(data['recommended_companies'])} Recommendations:")
            print("-" * 60)
            
            for i, company in enumerate(data['recommended_companies'], 1):
                print(f"\n{i}. {company['company_name']}")
                print(f"   Rating: {company['rating']} ⭐")
                print(f"   Experience: {company['experience_years']} years")
                print(f"   Services: {', '.join(company['services_provided'])}")
                print(f"   Best For: {company['best_for']}")
                print(f"   Location: {company['location']}")
                print(f"   Similarity: {company['similarity_score']}")
                print(f"   Score: {company['composite_score']}")
                print(f"   Reason: {company['reason']}")
            
            return True
        else:
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_stats():
    """Test stats endpoint"""
    print_section("Test: System Statistics")
    
    try:
        response = requests.get(f"{BASE_URL}/stats")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def run_all_tests():
    """Run all tests"""
    print("\n" + "🚀 Starting API Tests".center(60, "="))
    print(f"Testing API at: {BASE_URL}")
    
    # Wait a moment for server to be ready
    time.sleep(1)
    
    results = []
    
    # Test 1: Health check
    results.append(("Health Check", test_health_check()))
    
    # Test 2: Stats
    results.append(("Statistics", test_stats()))
    
    # Test 3: Various search queries
    test_queries = [
        "web development",
        "AI development",
        "mobile app",
        "build website",
        "e-commerce",
        "cloud services"
    ]
    
    for query in test_queries:
        results.append((f"Search: {query}", test_search(query, top_n=3)))
        time.sleep(0.5)  # Small delay between requests
    
    # Print summary
    print_section("Test Summary")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\n{'='*60}")
    print(f"Results: {passed}/{total} tests passed")
    print(f"{'='*60}\n")
    
    return passed == total


if __name__ == "__main__":
    print("\n⚠️  Make sure the API server is running!")
    print("   Start it with: python main.py\n")
    
    input("Press Enter to start tests...")
    
    success = run_all_tests()
    
    if success:
        print("🎉 All tests passed!")
    else:
        print("⚠️  Some tests failed. Check the output above.")
