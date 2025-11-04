import allure
from utils.api_client import APIClient

@allure.title("Delete User - positive")
def test_delete_user():
    response = APIClient.delete("/users/1")
    assert response.status_code == 200  # JSONPlaceholder מחזיר 200 ב-delete

