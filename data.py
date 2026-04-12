class CourierData:
    """Данные для создания курьера"""
    
    # Успешные данные
    VALID_COURIER = {
        "login": "valid_courier",
        "password": "valid_pass",
        "firstName": "ValidName"
    }
    
    # Данные без firstName (опциональное поле)
    WITHOUT_FIRSTNAME = {
        "login": "without_firstname",
        "password": "pass123"
    }
    
    # Шаблон для генерации уникальных данных
    @staticmethod
    def generate_valid_payload(login, password, first_name):
        return {
            "login": login,
            "password": password,
            "firstName": first_name
        }


class CourierErrors:
    """Ожидаемые сообщения об ошибках для курьера"""
    
    DUPLICATE_LOGIN = "Этот логин уже используется"
    MISSING_REQUIRED_FIELD = "Недостаточно данных для создания учетной записи"
    COURIER_NOT_FOUND = "Учетная запись не найдена"


class LoginData:
    """Данные для логина курьера"""
    
    @staticmethod
    def valid_login_payload(login, password):
        return {
            "login": login,
            "password": password
        }
    
    @staticmethod
    def without_login(password):
        return {
            "password": password
        }
    
    @staticmethod
    def without_password(login):
        return {
            "login": login
        }
    
    @staticmethod
    def wrong_login(login, password):
        return {
            "login": login,
            "password": password
        }
    
    @staticmethod
    def wrong_password(login, password):
        return {
            "login": login,
            "password": password
        }


class OrderData:
    """Данные для создания заказа"""
    
    # Базовая структура заказа
    BASE_ORDER = {
        "firstName": "Алексей",
        "lastName": "Иванов",
        "address": "ул. Центральная, 1",
        "metroStation": 1,
        "phone": "+79991234567",
        "rentTime": 5,
        "deliveryDate": "2024-12-31",
        "comment": "Тестовый заказ"
    }
    
    # Варианты цветов для параметризации
    COLOR_VARIANTS = [
        (["BLACK"], "только BLACK"),
        (["GREY"], "только GREY"),
        (["BLACK", "GREY"], "оба цвета"),
        (None, "без указания цвета"),
    ]
    
    @staticmethod
    def get_order_with_color(color):
        """Возвращает заказ с указанным цветом"""
        order = OrderData.BASE_ORDER.copy()
        if color:
            order["color"] = color
        return order


class OrderExpected:
    """Ожидаемые ответы для заказов"""
    
    @staticmethod
    def has_track(response):
        """Проверяет наличие track в ответе"""
        return "track" in response


class OrdersListExpected:
    """Ожидаемые ответы для списка заказов"""
    
    STATUS_CODE = 200
    ORDERS_FIELD = "orders"
    
    @staticmethod
    def is_orders_list(response):
        """Проверяет, что orders является списком"""
        return isinstance(response.get("orders"), list)


class ApiEndpoints:
    """URL эндпоинты API"""
    
    CREATE_COURIER = "/api/v1/courier"
    LOGIN_COURIER = "/api/v1/courier/login"
    CREATE_ORDER = "/api/v1/orders"
    GET_ORDERS = "/api/v1/orders"