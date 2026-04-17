import allure
import pytest
import requests
from config import BASE_URL
from helpers import generate_random_string

@allure.feature('Курьер')
@allure.story('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self, base_url, courier_data):
        with allure.step("Отправить запрос на создание курьера"):
            response = requests.post(f"{base_url}/api/v1/courier", json=courier_data)
        with allure.step("Проверить код ответа и тело"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier_fails(self, base_url, existing_courier):
        with allure.step("Повторно отправить запрос с теми же данными"):
            response = requests.post(f"{base_url}/api/v1/courier", json=existing_courier)
        with allure.step("Проверить код 409 и сообщение об ошибке"):
            assert response.status_code == 409
            assert response.json().get("message") == "Этот логин уже используется. Попробуйте другой."

    @allure.title('Создание курьера без обязательного поля')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_missing_field(self, base_url, missing_field):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        del payload[missing_field]
        with allure.step(f"Отправить запрос без поля {missing_field}"):
            response = requests.post(f"{base_url}/api/v1/courier", json=payload)
        with allure.step("Проверить код 400 и сообщение об ошибке"):
            assert response.status_code == 400
            assert response.json().get("message") == "Недостаточно данных для создания учетной записи"