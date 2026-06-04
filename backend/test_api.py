"""
Quick API test script
Run: python test_api.py
"""
import requests
import json

# API base URL - change this to your deployed URL
BASE_URL = "http://localhost:8000/api"

def print_response(response):
    """Pretty print response"""
    print(f"Status: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2))
    except:
        print(response.text)
    print("-" * 50)

def test_register():
    """Test user registration"""
    print("\n1. Testing Registration...")
    url = f"{BASE_URL}/auth/register/"
    data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123",
        "password2": "testpass123",
        "first_name": "Test",
        "last_name": "User"
    }
    response = requests.post(url, json=data)
    print_response(response)
    
    if response.status_code == 201:
        return response.json()['tokens']['access']
    return None

def test_login():
    """Test user login"""
    print("\n2. Testing Login...")
    url = f"{BASE_URL}/auth/login/"
    data = {
        "username": "testuser",
        "password": "testpass123"
    }
    response = requests.post(url, json=data)
    print_response(response)
    
    if response.status_code == 200:
        return response.json()['access']
    return None

def test_profile(token):
    """Test getting user profile"""
    print("\n3. Testing Profile...")
    url = f"{BASE_URL}/auth/profile/"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    print_response(response)

def test_categories(token):
    """Test getting categories"""
    print("\n4. Testing Categories List...")
    url = f"{BASE_URL}/categories/"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    print_response(response)

def test_movies(token):
    """Test getting movies"""
    print("\n5. Testing Movies List...")
    url = f"{BASE_URL}/movies/"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    print_response(response)

def test_movies_with_filters(token):
    """Test movies with filters"""
    print("\n6. Testing Movies with Search...")
    url = f"{BASE_URL}/movies/?search=test"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    print_response(response)

def main():
    """Run all tests"""
    print("=" * 50)
    print("Movie Catalog API Test")
    print("=" * 50)
    
    # Try to register, if fails, try to login
    token = test_register()
    if not token:
        print("\nRegistration failed, trying login...")
        token = test_login()
    
    if not token:
        print("\nCouldn't get authentication token. Please check your API.")
        return
    
    print(f"\nAuthentication successful! Token: {token[:20]}...")
    
    # Run authenticated tests
    test_profile(token)
    test_categories(token)
    test_movies(token)
    test_movies_with_filters(token)
    
    print("\n" + "=" * 50)
    print("Tests completed!")
    print("=" * 50)

if __name__ == "__main__":
    main()
