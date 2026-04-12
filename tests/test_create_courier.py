import allure
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client import APIClient
from urls import Urls
from helpers import generate_random_string
from data import CourierData, CourierErrors


@allure.feature("Создание курьера")
class TestCreateCourier:
    
    @allure.title("Создание курьера с корректными данными - возвращает код 201")
    @allure.story("Позитивные тесты")
    def test_create_courier_returns_201(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = CourierData.generate_valid_payload(login, password, first_name)
        
        client = APIClient()
        response = client.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 201
    
    @allure.title("Создание курьера с корректными данными - возвращает ok true")
    @allure.story("Позитивные тесты")
    def test_create_courier_returns_ok_true(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = CourierData.generate_valid_payload(login, password, first_name)
        
        client = APIClient()
        response = client.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.json() == {"ok": True}
    
    @allure.title("Создание курьера без firstName - возвращает код 201")
    @allure.story("Позитивные тесты")
    def test_create_courier_without_firstname_returns_201(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        
        payload = {
            "login": login,
            "password": password
        }
        
        client = APIClient()
        response = client.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 201
    
    @allure.title("Создание дубликата курьера - возвращает код 409 и сообщение об ошибке")
    @allure.story("Негативные тесты")
    def test_create_duplicate_courier_fails(self, create_courier_and_get_data):
        payload = CourierData.generate_valid_payload(
            create_courier_and_get_data["login"],
            create_courier_and_get_data["password"],
            create_courier_and_get_data["first_name"]
        )
        
        client = APIClient()
        response = client.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 409
        error_message = response.json()["message"]
        assert CourierErrors.DUPLICATE_LOGIN in error_message
    
    @allure.title("Создание курьера с отсутствующими обязательными полями")
    @allure.story("Негативные тесты - валидация")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_fields(self, missing_field):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        del payload[missing_field]
        
        client = APIClient()
        response = client.post(Urls.CREATE_COURIER, data=payload)
        
        assert response.status_code == 400
        assert response.json()["message"] == CourierErrors.MISSING_REQUIRED_FIELD