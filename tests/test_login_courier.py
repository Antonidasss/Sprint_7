import allure
import pytest
import requests
from config import BASE_URL

@allure.feature('Курьер')
@allure.story('Логин курьера')
class TestLoginCourier:

    @allure.title('Успешная авторизация')
    def test_login_courier_success(self, base_url, existing_courier):
        login_data = {
            "login": existing_courier["login"],
            "password": existing_courier["password"]
        }
        with allure.step("Отправить запрос на логин"):
            response = requests.post(f"{base_url}/api/v1/courier/login", data=login_data)
        with allure.step("Проверить статус 200 и наличие id"):
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.title('Авторизация с неверным логином')
    def test_login_wrong_login(self, base_url, existing_courier):
        login_data = {
            "login": "wrong_" + existing_courier["login"],
            "password": existing_courier["password"]
        }
        with allure.step("Отправить запрос с неверным логином"):
            response = requests.post(f"{base_url}/api/v1/courier/login", data=login_data)
        with allure.step("Проверить статус 404 и сообщение"):
            assert response.status_code == 404
            assert response.json().get("message") == "Учетная запись не найдена"

    @allure.title('Авторизация с неверным паролем')
    def test_login_wrong_password(self, base_url, existing_courier):
        login_data = {
            "login": existing_courier["login"],
            "password": "wrong_pass"
        }
        with allure.step("Отправить запрос с неверным паролем"):
            response = requests.post(f"{base_url}/api/v1/courier/login", data=login_data)
        with allure.step("Проверить статус 404 и сообщение"):
            assert response.status_code == 404
            assert response.json().get("message") == "Учетная запись не найдена"

    @allure.title('Авторизация без поля login')
    def test_login_missing_login(self, base_url, existing_courier):
        login_data = {"password": existing_courier["password"]}
        with allure.step("Отправить запрос без логина"):
            response = requests.post(f"{base_url}/api/v1/courier/login", data=login_data)
        with allure.step("Проверить статус 400 и сообщение"):
            assert response.status_code == 400
            assert response.json().get("message") == "Недостаточно данных для входа"

    @allure.title('Авторизация без поля password (известный баг API)')
    @pytest.mark.xfail(reason="API возвращает 504 вместо 400", strict=False)
    def test_login_missing_password(self, base_url, existing_courier):
        login_data = {"login": existing_courier["login"]}
        with allure.step("Отправить запрос без пароля"):
            response = requests.post(f"{base_url}/api/v1/courier/login", data=login_data)
        with allure.step("Проверить статус 400 и сообщение"):
            assert response.status_code == 400
            assert response.json().get("message") == "Недостаточно данных для входа"

    @allure.title('Авторизация несуществующего пользователя')
    def test_login_nonexistent_user(self, base_url):
        login_data = {"login": "no_such_user", "password": "anypass"}
        with allure.step("Отправить запрос с несуществующим логином"):
            response = requests.post(f"{base_url}/api/v1/courier/login", data=login_data)
        with allure.step("Проверить статус 404 и сообщение"):
            assert response.status_code == 404
            assert response.json().get("message") == "Учетная запись не найдена"