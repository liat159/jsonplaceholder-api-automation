import pytest
import allure
from utils.api_client import APIClient
from utils.data_builder import user_payload

@pytest.mark.parametrize(
    "name, username, email",
    [
        ("Alice", "alice01", "alice@example.com"),
        ("Bob", "bob02", "bob@example.com"),
        ("Charlie", "charlie03", "charlie@example.com")
    ]
)
@allure.title("Create User - parameterized test")
def test_create_user_parametrized(name, username, email):
    payload = user_payload(name=name, username=username, email=email)
    response = APIClient.post("/users", payload)
    assert response.status_code == 201
    json_data = response.json()
    assert json_data["name"] == name
    assert json_data["username"] == username
    assert json_data["email"] == email
    assert "id" in json_data
