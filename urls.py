class Urls:
    # Базовый URL
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    
    # Эндпоинты для курьеров
    CREATE_COURIER = '/api/v1/courier'
    LOGIN_COURIER = '/api/v1/courier/login'
    DELETE_COURIER = '/api/v1/courier/{}'  # для удаления по ID
    
    # Эндпоинты для заказов
    CREATE_ORDER = '/api/v1/orders'
    GET_ORDERS = '/api/v1/orders'