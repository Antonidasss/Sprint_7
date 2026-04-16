import allure
import requests

@allure.feature('Заказ')
@allure.story('Получение списка заказов')
class TestOrdersList:

    @allure.title('Тело ответа содержит список заказов')
    def test_orders_list_returns_list(self, base_url):
        response = requests.get(f"{base_url}/api/v1/orders")
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)