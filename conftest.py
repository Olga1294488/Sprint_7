import pytest
from api_client import APIClient


@pytest.fixture
def api_client():
    """Фикстура для создания API клиента"""
    return APIClient()