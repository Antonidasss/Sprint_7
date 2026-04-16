import allure
import pytest
import requests
from helpers import generate_random_string

@allure.feature('Заказ')
@allure.story('Создание заказа')
class TestCreateOrder:

    # Данные для заказа (постоянная часть)
    order_data_template = {
        "firstName": "Иван",
        "lastName": "Петров",
        "address": "ул. Центральная, 1",
        "metroStation": 4,
        "phone": "+7 800 555 35 35",
        "rentTime": 5,
        "deliveryDate": "2025-12-31",
        "comment": "Позвонить за час"
    }

    @allure.title('Создание заказа с цветом BLACK')
    def test_create_order_black_color(self, base_url):
        order_data = self.order_data_template.copy()
        order_data["color"] = ["BLACK"]
        response = requests.post(f"{base_url}/api/v1/orders", json=order_data)
        assert response.status_code == 201
        assert "track" in response.json()

    @allure.title('Создание заказа с цветом GREY')
    def test_create_order_grey_color(self, base_url):
        order_data = self.order_data_template.copy()
        order_data["color"] = ["GREY"]
        response = requests.post(f"{base_url}/api/v1/orders", json=order_data)
        assert response.status_code == 201
        assert "track" in response.json()

    @allure.title('Создание заказа с двумя цветами')
    def test_create_order_both_colors(self, base_url):
        order_data = self.order_data_template.copy()
        order_data["color"] = ["BLACK", "GREY"]
        response = requests.post(f"{base_url}/api/v1/orders", json=order_data)
        assert response.status_code == 201
        assert "track" in response.json()

    @allure.title('Создание заказа без указания цвета')
    def test_create_order_no_color(self, base_url):
        order_data = self.order_data_template.copy()
        # поле color не передаём
        response = requests.post(f"{base_url}/api/v1/orders", json=order_data)
        assert response.status_code == 201
        assert "track" in response.json()