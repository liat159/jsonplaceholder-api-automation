import allure
from utils.api_client import APIClient
from utils.data_builder import user_payload

@allure.title("Create User - positive")
def test_create_user():
    payload = user_payload()
    response = APIClient.post("/users", payload)
    assert response.status_code == 201
    json_data = response.json()
    assert json_data["name"] == payload["name"]
    assert json_data["username"] == payload["username"]
    assert json_data["email"] == payload["email"]
    assert "id" in json_data
