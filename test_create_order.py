import allure
import pytest
from api_client import APIClient


class TestCreateOrder:
    
    @allure.title('Создание заказа - можно указать цвет BLACK')
    def test_create_order_with_black_color_returns_track(self):
        client = APIClient()
        order_data = {
            "firstName": "Алексей",
            "lastName": "Иванов",
            "address": "ул. Центральная, 1",
            "metroStation": 1,
            "phone": "+79991234567",
            "rentTime": 5,
            "deliveryDate": "2024-12-31",
            "comment": "Тестовый заказ",
            "color": ["BLACK"]
        }
        
        response = client.post('/api/v1/orders', json=order_data)
        
        assert "track" in response.json()
    
    @allure.title('Создание заказа - можно указать цвет GREY')
    def test_create_order_with_grey_color_returns_track(self):
        client = APIClient()
        order_data = {
            "firstName": "Алексей",
            "lastName": "Иванов",
            "address": "ул. Центральная, 1",
            "metroStation": 1,
            "phone": "+79991234567",
            "rentTime": 5,
            "deliveryDate": "2024-12-31",
            "comment": "Тестовый заказ",
            "color": ["GREY"]
        }
        
        response = client.post('/api/v1/orders', json=order_data)
        
        assert "track" in response.json()
    
    @allure.title('Создание заказа - можно указать оба цвета')
    def test_create_order_with_both_colors_returns_track(self):
        client = APIClient()
        order_data = {
            "firstName": "Алексей",
            "lastName": "Иванов",
            "address": "ул. Центральная, 1",
            "metroStation": 1,
            "phone": "+79991234567",
            "rentTime": 5,
            "deliveryDate": "2024-12-31",
            "comment": "Тестовый заказ",
            "color": ["BLACK", "GREY"]
        }
        
        response = client.post('/api/v1/orders', json=order_data)
        
        assert "track" in response.json()
    
    @allure.title('Создание заказа - можно не указывать цвет')
    def test_create_order_without_color_returns_track(self):
        client = APIClient()
        order_data = {
            "firstName": "Алексей",
            "lastName": "Иванов",
            "address": "ул. Центральная, 1",
            "metroStation": 1,
            "phone": "+79991234567",
            "rentTime": 5,
            "deliveryDate": "2024-12-31",
            "comment": "Тестовый заказ"
        }
        
        response = client.post('/api/v1/orders', json=order_data)
        
        assert "track" in response.json()
    
    @allure.title('Создание заказа - track является числом')
    def test_create_order_track_is_integer(self):
        client = APIClient()
        order_data = {
            "firstName": "Алексей",
            "lastName": "Иванов",
            "address": "ул. Центральная, 1",
            "metroStation": 1,
            "phone": "+79991234567",
            "rentTime": 5,
            "deliveryDate": "2024-12-31",
            "comment": "Тестовый заказ"
        }
        
        response = client.post('/api/v1/orders', json=order_data)
        
        assert isinstance(response.json()["track"], int)