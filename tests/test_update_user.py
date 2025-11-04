import allure
from utils.api_client import APIClient
from utils.data_builder import user_payload

@allure.title("Update User - positive")
def test_update_user():
    payload = user_payload(name="Liat Updated")
    response = APIClient.put("/users/1", payload)
    assert response.status_code in (200, 201)
    json_data = response.json()
    assert json_data["name"] == payload["name"]
