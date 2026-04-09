import allure
from api_client import APIClient


class TestGetOrders:
    
    @allure.title('Список заказов - запрос возвращает код 200')
    def test_get_orders_returns_200(self):
        client = APIClient()
        response = client.get('/api/v1/orders')
        
        assert response.status_code == 200
    
    @allure.title('Список заказов - тело ответа содержит список orders')
    def test_get_orders_contains_orders_list(self):
        client = APIClient()
        response = client.get('/api/v1/orders')
        
        assert "orders" in response.json()
    
    @allure.title('Список заказов - orders является списком')
    def test_get_orders_orders_is_list(self):
        client = APIClient()
        response = client.get('/api/v1/orders')
        
        assert isinstance(response.json()["orders"], list)