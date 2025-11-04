import allure
from utils.api_client import APIClient

@allure.title("Get non-existing user (edge case)")
def test_get_non_existing_user():
    response = APIClient.get("/users/9999")
    assert response.status_code == 404

@allure.title("Delete non-existing user (edge case)")
def test_delete_non_existing_user():
    response = APIClient.delete("/users/9999")
    assert response.status_code == 200  # JSONPlaceholder returns 200 for DELETE
