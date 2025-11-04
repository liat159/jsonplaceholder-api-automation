import allure
from utils.api_client import APIClient

@allure.title("Get User - positive")
def test_get_user():
    response = APIClient.get("/users/1")
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["id"] == 1

