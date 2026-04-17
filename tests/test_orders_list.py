import allure
import requests
from config import BASE_URL

@allure.feature('Заказ')
@allure.story('Получение списка заказов')
class TestOrdersList:

    @allure.title('Тело ответа содержит список заказов')
    def test_orders_list_returns_list(self, base_url):
        with allure.step("Отправить GET запрос на /api/v1/orders"):
            response = requests.get(f"{base_url}/api/v1/orders")
        with allure.step("Проверить статус 200 и наличие поля orders с типом list"):
            assert response.status_code == 200
            assert "orders" in response.json()
            assert isinstance(response.json()["orders"], list)