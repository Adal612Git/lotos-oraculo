"""
Quick test to verify API is accessible
"""
import requests
import time

print("[*] Waiting for API to start...")
time.sleep(2)

try:
    response = requests.get("http://localhost:8000/")
    print(f"\n[OK] API is running!")
    print(f"Response: {response.json()}")
    
    # List ideas
    print("\n[*] Fetching ideas...")
    ideas_response = requests.get("http://localhost:8000/api/ideas")
    ideas = ideas_response.json()
    print(f"[OK] Found {len(ideas)} ideas in database")
    
    for idea in ideas:
        print(f"\n  - {idea['name']}")
        if idea.get('latest_score'):
            score = idea['latest_score']
            print(f"    Overall Score: {score['overall_score']:.1f}/100")
            print(f"    Risk-Adj EV: ${score['risk_adjusted_ev']:,.0f}")
    
    print("\n[SUCCESS] API is fully functional!")
    print("[INFO] Open http://localhost:8000/docs for interactive API documentation")
    
except requests.exceptions.ConnectionError:
    print("[ERROR] Could not connect to API. Make sure it's running.")
except Exception as e:
    print(f"[ERROR] {e}")
