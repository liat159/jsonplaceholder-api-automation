import pytest
import allure
from utils.api_client import APIClient
from utils.data_builder import user_payload

@allure.title("Create User - missing fields (negative)")
def test_create_user_missing_fields():
    payload = {"name": "Liat"}  # missing username and email
    response = APIClient.post("/users", payload)
    assert response.status_code == 201  # JSONPlaceholder still returns 201
    json_data = response.json()
    assert "id" in json_data

@allure.title("Access invalid endpoint (negative)")
def test_invalid_endpoint():
    response = APIClient.get("/invalid_endpoint")
    assert response.status_code == 404
