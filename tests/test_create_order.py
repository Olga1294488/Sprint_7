import allure
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client import APIClient
from urls import Urls
from data import OrderData, OrderExpected


@allure.feature("Создание заказа")
class TestCreateOrder:
    
    @allure.title("Создание заказа с различными вариантами цветов - возвращает track")
    @allure.story("Параметризация цветов")
    @pytest.mark.parametrize("colors, description", OrderData.COLOR_VARIANTS)
    def test_create_order_with_colors_returns_track(self, colors, description):
        with allure.step(f"Создание заказа с цветом: {description}"):
            order_data = OrderData.get_order_with_color(colors)
        
        client = APIClient()
        response = client.post(Urls.CREATE_ORDER, json=order_data)
        
        assert OrderExpected.has_track(response.json())
    
    @allure.title("Создание заказа - track является числом")
    @allure.story("Позитивные тесты")
    def test_create_order_track_is_integer(self):
        order_data = OrderData.get_order_with_color(None)
        
        client = APIClient()
        response = client.post(Urls.CREATE_ORDER, json=order_data)
        track = response.json()["track"]
        
        assert isinstance(track, int)