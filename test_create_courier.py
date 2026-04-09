import allure
import pytest
from api_client import APIClient
from helpers import generate_random_string, register_new_courier_and_return_login_password


class TestCreateCourier:
    
    @allure.title('Создание курьера - успешный запрос возвращает код 201')
    def test_create_courier_returns_201_status_code(self):
        client = APIClient()
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.status_code == 201
    
    @allure.title('Создание курьера - успешный запрос возвращает ok true')
    def test_create_courier_returns_ok_true(self):
        client = APIClient()
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.json() == {"ok": True}
    
    @allure.title('Создание курьера - нельзя создать двух одинаковых курьеров (код 409)')
    def test_create_duplicate_courier_returns_409(self):
        # Создаём первого курьера
        courier_data = register_new_courier_and_return_login_password()
        assert courier_data, "Курьер не был создан"
        
        client = APIClient()
        payload = {
            "login": courier_data[0],
            "password": courier_data[1],
            "firstName": courier_data[2]
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.status_code == 409
    
    @allure.title('Создание курьера - ошибка при создании дубликата содержит правильное сообщение')
    def test_create_duplicate_courier_error_message(self):
        courier_data = register_new_courier_and_return_login_password()
        assert courier_data, "Курьер не был создан"
        
        client = APIClient()
        payload = {
            "login": courier_data[0],
            "password": courier_data[1],
            "firstName": courier_data[2]
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        # Проверяем, что сообщение содержит ключевую фразу об ошибке
        error_message = response.json()["message"]
        assert "уже используется" in error_message or "используется" in error_message
    
    @allure.title('Создание курьера - запрос без логина возвращает код 400')
    def test_create_courier_without_login_returns_400(self):
        client = APIClient()
        payload = {
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.status_code == 400
    
    @allure.title('Создание курьера - запрос без логина возвращает ошибку')
    def test_create_courier_without_login_error_message(self):
        client = APIClient()
        payload = {
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
    
    @allure.title('Создание курьера - запрос без пароля возвращает код 400')
    def test_create_courier_without_password_returns_400(self):
        client = APIClient()
        payload = {
            "login": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.status_code == 400
    
    @allure.title('Создание курьера - запрос без пароля возвращает ошибку')
    def test_create_courier_without_password_error_message(self):
        client = APIClient()
        payload = {
            "login": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
    
    @allure.title('Создание курьера - можно создать курьера без firstName (код 201)')
    def test_create_courier_without_firstname_returns_201(self):
        client = APIClient()
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        }
        
        response = client.post('/api/v1/courier', data=payload)
        
        assert response.status_code == 201