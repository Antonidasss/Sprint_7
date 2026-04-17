import allure
import pytest
import requests
from config import BASE_URL

@allure.feature('Заказ')
@allure.story('Создание заказа')
class TestCreateOrder:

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

    @allure.title('Создание заказа с различными комбинациями цветов')
    @pytest.mark.parametrize('colors', [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        None
    ])
    def test_create_order_color_combinations(self, base_url, colors):
        order_data = self.order_data_template.copy()
        if colors is not None:
            order_data["color"] = colors
        with allure.step(f"Отправить запрос на создание заказа с цветами {colors}"):
            response = requests.post(f"{base_url}/api/v1/orders", json=order_data)
        with allure.step("Проверить статус 201 и наличие track"):
            assert response.status_code == 201
            assert "track" in response.json()