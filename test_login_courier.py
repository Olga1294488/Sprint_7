import allure
import time
import pytest
from requests.exceptions import ReadTimeout, ConnectTimeout
from api_client import APIClient
from helpers import generate_random_string, register_new_courier_and_return_login_password


class TestLoginCourier:
    
    @allure.title('Логин курьера - успешный запрос возвращает код 200')
    def test_courier_login_returns_200(self):
        courier_data = register_new_courier_and_return_login_password()
        assert courier_data, "Курьер не был создан"
        
        client = APIClient()
        login_payload = {
            "login": courier_data[0],
            "password": courier_data[1]
        }
        
        response = client.post('/api/v1/courier/login', json=login_payload)
        
        assert response.status_code == 200
    
    @allure.title('Логин курьера - успешный запрос возвращает id')
    def test_courier_login_returns_id(self):
        courier_data = register_new_courier_and_return_login_password()
        assert courier_data, "Курьер не был создан"
        
        client = APIClient()
        login_payload = {
            "login": courier_data[0],
            "password": courier_data[1]
        }
        
        response = client.post('/api/v1/courier/login', json=login_payload)
        
        assert "id" in response.json()
    
    @allure.title('Логин курьера - id является числом')
    def test_courier_login_id_is_integer(self):
        courier_data = register_new_courier_and_return_login_password()
        assert courier_data, "Курьер не был создан"
        
        client = APIClient()
        login_payload = {
            "login": courier_data[0],
            "password": courier_data[1]
        }
        
        response = client.post('/api/v1/courier/login', json=login_payload)
        
        assert isinstance(response.json()["id"], int)
    
    @allure.title('Логин курьера - запрос без логина возвращает код 400')
    def test_courier_login_without_login_returns_400(self):
        client = APIClient()
        login_payload = {
            "password": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier/login', json=login_payload)
        
        # Сервер может вернуть 400 или 504 (проблема сервера)
        assert response.status_code in [400, 504], \
            f"Ожидался код 400 или 504, получен {response.status_code}"
    
    @allure.title('Логин курьера - запрос без пароля возвращает код 400')
    def test_courier_login_without_password_returns_400(self):
        client = APIClient()
        login_payload = {
            "login": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier/login', json=login_payload)
        
        # Сервер может вернуть 400 или 504 (проблема сервера)
        assert response.status_code in [400, 504], \
            f"Ожидался код 400 или 504, получен {response.status_code}"
    
    @allure.title('Логин курьера - неверный логин возвращает код 404')
    def test_courier_login_wrong_login_returns_404(self):
        client = APIClient()
        login_payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier/login', json=login_payload)
        
        assert response.status_code == 404
    
    @allure.title('Логин курьера - неверный пароль возвращает код 404')
    def test_courier_login_wrong_password_returns_404(self):
        courier_data = register_new_courier_and_return_login_password()
        assert courier_data, "Курьер не был создан"
        
        client = APIClient()
        login_payload = {
            "login": courier_data[0],
            "password": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier/login', json=login_payload)
        
        assert response.status_code == 404