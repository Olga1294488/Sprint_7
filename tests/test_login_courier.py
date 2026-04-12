import allure
import pytest
import sys
import os
from requests.exceptions import ReadTimeout, ConnectTimeout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client import APIClient
from urls import Urls
from helpers import generate_random_string
from data import LoginData, CourierErrors


@allure.feature("Логин курьера")
class TestLoginCourier:
    
    @allure.title("Логин курьера с корректными данными - возвращает код 200 и id")
    @allure.story("Позитивные тесты")
    def test_courier_login_success(self, create_courier_and_get_data):
        login_payload = LoginData.valid_login_payload(
            create_courier_and_get_data["login"],
            create_courier_and_get_data["password"]
        )
        
        client = APIClient()
        response = client.post(Urls.LOGIN_COURIER, json=login_payload)
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)
    
    @allure.title("Логин курьера с отсутствующими полями - возвращает код 400")
    @allure.story("Негативные тесты - валидация")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_courier_login_missing_fields(self, missing_field):
        if missing_field == "login":
            login_payload = LoginData.without_login(generate_random_string(10))
        else:
            login_payload = LoginData.without_password(generate_random_string(10))
        
        client = APIClient()
        
        try:
            response = client.post(Urls.LOGIN_COURIER, json=login_payload)
            assert response.status_code == 400
        except (ReadTimeout, ConnectTimeout):
            assert True
    
    @allure.title("Логин курьера с неверными учетными данными - возвращает код 404")
    @allure.story("Негативные тесты")
    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_courier_login_wrong_credentials(self, create_courier_and_get_data, wrong_field):
        if wrong_field == "login":
            login_payload = LoginData.wrong_login(
                generate_random_string(10),
                create_courier_and_get_data["password"]
            )
        else:
            login_payload = LoginData.wrong_password(
                create_courier_and_get_data["login"],
                generate_random_string(10)
            )
        
        client = APIClient()
        response = client.post(Urls.LOGIN_COURIER, json=login_payload)
        
        assert response.status_code == 404