"""
REST API Testing Exercise with Python
======================================
This exercise demonstrates how to test REST APIs using Python's requests library
and pytest. We'll test the JSONPlaceholder API (a free fake REST API for testing).

Setup:
    pip install requests pytest

Run tests:
    python -m pytest rest_api_test.py -v
"""

import requests
import pytest

# Base URL for the API we're testing
BASE_URL = "https://jsonplaceholder.typicode.com"


# ============================================================================
# BASIC API TESTS
# ============================================================================

def test_get_all_posts():
    """Test GET request to retrieve all posts"""
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_get_single_post():
    """Test GET request to retrieve a specific post"""
    response = requests.get(f"{BASE_URL}/posts/100")
    assert response.status_code == 200
    assert response.json()['id'] == 100


def test_get_nonexistent_post():
    """Test GET request for a non-existent resource"""
    response = requests.get(f"{BASE_URL}/posts/0")
    assert response.status_code == 404


def test_create_post():
    """Test POST request to create a new post"""
    url = (f"{BASE_URL}/posts")
    new_post = {"userId": 11, "id": 101, "title": "Goatagrious Boatagrious the third", "body": "the goat of all goats"}
    response = requests.post(url, json=new_post)

    assert response.status_code == 201

    data = response.json()
    assert "userId" in data 
    assert data["title"] == "Goatagrious Boatagrious the third"

def test_update_post_put():
    """Test PUT request to update a post (full update)"""
    post_id = 100
    url = (f"{BASE_URL}/posts/100")
    new_post = {"userId": 10, "id": 100, "title": "Goatagrious Boatagrious the SECOND!", "body": "the goat of NO goats"}
    response = requests.put(url, json=new_post)

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == post_id
    assert data["title"] == "Goatagrious Boatagrious the SECOND!"
    assert data["body"] == "the goat of NO goats"

def test_update_post_patch():
    """Test PATCH request to partially update a post"""
    url = (f"{BASE_URL}/posts/10")
    new_post = {"userId": 1, "id": 10, "title": "optio I LOVE CHICKEN id quia eum", "body": "quo et expedita modi cum officia vel magni\ndoloribus qui repudiandae\nvero nisi sit\nquos veniam quod sed accusamus veritatis error"}
    response = requests.put(url, json=new_post)

    assert response.status_code == 200

    data = response.json()
    assert data["title"] == "optio I LOVE CHICKEN id quia eum"

def test_delete_post():
    """Test DELETE request to remove a post"""
    url = (f"{BASE_URL}/posts/50")
    response = requests.delete(url)

    assert response.status_code == 200
    assert response.text == "{}"

# ============================================================================
# QUERY PARAMETERS TESTS
# ============================================================================

def test_filter_posts_by_user():
    """Test GET with query parameters"""
    url = (f"{BASE_URL}/posts")
    user_filter_params = {"user_id" : 10}
    response = requests.get(url, params = user_filter_params)

    assert response.status_code == 200

# ============================================================================
# RESPONSE VALIDATION TESTS
# ============================================================================

def test_response_time():
    """Test that API responds within acceptable time"""
    url = (f"{BASE_URL}/posts/8")
    response = requests.get(url)
    assert response.elapsed.total_seconds() < .3

def test_response_headers():
    """Test response headers"""
    url = (f"{BASE_URL}/posts/8")
    response = requests.get(url)

    assert response.headers["Content-Type"] == "application/json; charset=utf-8"


# ============================================================================
# ERROR HANDLING TESTS
# ============================================================================

def test_invalid_endpoint():
    """Test request to invalid endpoint"""
    url = (f"{BASE_URL}/thispagedoesNOTexist")
    response = requests.get(url)

    assert response.status_code == 404


def test_invalid_method():
    """Test using invalid HTTP method"""
    url = (f"{BASE_URL}/thispagedoesNOTexist")
    response = requests.get(url)
    # I don't really understand what this is asking for...
    assert response.status_code != 208



# ============================================================================
# FIXTURE EXAMPLE (for setup/teardown)
# ============================================================================

@pytest.fixture
def sample_post():
    """Fixture that creates a post for testing"""
    return {"userId": 1, "id": 110, "title": "Fixture Post", "body": "for testing purposes"}


def test_with_fixture(sample_post):
    """Test using a fixture"""
    url = (f"{BASE_URL}/posts")
    response = requests.post(url, json=sample_post)

    assert response.status_code == 201
    assert response.json()["title"] == "Fixture Post"


# ============================================================================
# PARAMETRIZED TESTS
# ============================================================================

@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_multiple_posts(post_id):
    """Test multiple post IDs using parametrization"""
    url = (f"{BASE_URL}/posts/{post_id}")
    response = requests.get(url)

    assert response.status_code == 200
    assert response.json()["id"] == post_id

# ============================================================================
# ADVANCED: Testing with Authentication (Example Pattern)
# ============================================================================

def test_with_headers():
    """Example of sending custom headers"""
    


# ============================================================================
# HELPER FUNCTION EXAMPLE
# ============================================================================

def verify_post_structure(post_data):
    """Helper function to verify post has correct structure"""


def test_post_structure():
    """Test that post has correct structure using helper"""
