import allure
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client import APIClient
from urls import Urls
from data import OrdersListExpected


@allure.feature("Получение списка заказов")
class TestGetOrders:
    
    @allure.title("Запрос списка заказов - возвращает код 200")
    @allure.story("Позитивные тесты")
    def test_get_orders_returns_200(self):
        client = APIClient()
        response = client.get(Urls.GET_ORDERS)
        
        assert response.status_code == OrdersListExpected.STATUS_CODE
    
    @allure.title("Запрос списка заказов - тело ответа содержит поле orders")
    @allure.story("Позитивные тесты")
    def test_get_orders_contains_orders_field(self):
        client = APIClient()
        response = client.get(Urls.GET_ORDERS)
        
        assert OrdersListExpected.ORDERS_FIELD in response.json()
    
    @allure.title("Запрос списка заказов - orders является списком")
    @allure.story("Позитивные тесты")
    def test_get_orders_orders_is_list(self):
        client = APIClient()
        response = client.get(Urls.GET_ORDERS)
        
        assert OrdersListExpected.is_orders_list(response.json())