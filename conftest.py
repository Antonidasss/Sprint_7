import pytest
import requests
import allure
from config import BASE_URL
from helpers import generate_random_string

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def courier_data():
    """Генерирует данные курьера (НЕ создаёт)"""
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    payload = {"login": login, "password": password, "firstName": first_name}
    return payload

@pytest.fixture
def existing_courier(courier_data):
    """Создаёт курьера перед тестом и удаляет после"""
    with allure.step("Создать курьера через API"):
        response = requests.post(f"{BASE_URL}/api/v1/courier", json=courier_data)
        if response.status_code != 201:
            raise Exception(f"Не удалось создать курьера: {response.status_code} {response.text}")

    yield courier_data

    with allure.step("Удалить курьера"):
        login_resp = requests.post(f"{BASE_URL}/api/v1/courier/login", 
                                   data={"login": courier_data["login"], 
                                         "password": courier_data["password"]})
        if login_resp.status_code == 200:
            courier_id = login_resp.json().get("id")
            if courier_id:
                requests.delete(f"{BASE_URL}/api/v1/courier/{courier_id}")