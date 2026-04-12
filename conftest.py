import pytest
from api_client import APIClient
from urls import Urls
from helpers import register_new_courier_and_return_login_password


@pytest.fixture
def create_courier_and_get_data():
    
    courier_data = register_new_courier_and_return_login_password()
    assert courier_data, "Курьер не был создан"
    
    # Получаем ID курьера для возможного использования
    client = APIClient()
    login_response = client.post(Urls.LOGIN_COURIER, json={
        "login": courier_data[0],
        "password": courier_data[1]
    })
    
    courier_id = None
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
    
    # Возвращаем данные курьера и его ID
    return {
        "login": courier_data[0],
        "password": courier_data[1],
        "first_name": courier_data[2],
        "id": courier_id
    }


@pytest.fixture
def create_and_delete_courier(create_courier_and_get_data):
    
    courier_info = create_courier_and_get_data
    
    yield courier_info  # Передаём данные в тест
    
    # Постусловие: удаляем курьера после теста
    if courier_info.get("id"):
        client = APIClient()
        client.delete(Urls.DELETE_COURIER.format(courier_info["id"]))