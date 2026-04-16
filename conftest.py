import pytest
import requests
from helpers import generate_random_string

BASE_URL = "https://qa-scooter.praktikum-services.ru"

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def courier_data():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    payload = {"login": login, "password": password, "firstName": first_name}
    yield payload
    # Удаление после теста
    try:
        login_resp = requests.post(f"{BASE_URL}/api/v1/courier/login", data={"login": login, "password": password})
        if login_resp.status_code == 200:
            courier_id = login_resp.json().get("id")
            if courier_id:
                requests.delete(f"{BASE_URL}/api/v1/courier/{courier_id}")
    except:
        pass

@pytest.fixture
def existing_courier(courier_data):
    response = requests.post(f"{BASE_URL}/api/v1/courier", json=courier_data)
    assert response.status_code == 201
    return courier_data