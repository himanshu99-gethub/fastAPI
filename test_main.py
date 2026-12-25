from fastapi.testclient import TestClient
from main import app

# Create a test client
client = TestClient(app)


# Test 1: Home API
def test_home():

    response = client.get("/")

    assert response.status_code == 200


# Test 2: Check JSON response
def test_home_message():

    response = client.get("/")

    assert response.json()["message"] == "Hello, Welcome to Coding School"