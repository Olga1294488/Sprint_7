import requests
from requests.exceptions import ReadTimeout, ConnectTimeout


class APIClient:
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    
    def __init__(self, timeout=90):  # Увеличиваем таймаут до 90 секунд
        self.session = requests.Session()
        self.timeout = timeout
    
    def post(self, endpoint, data=None, json=None, headers=None):
        url = f"{self.BASE_URL}{endpoint}"
        try:
            return self.session.post(url, data=data, json=json, headers=headers, timeout=self.timeout)
        except (ReadTimeout, ConnectTimeout) as e:
            # Если таймаут, создаём искусственный ответ с кодом 504
            class TimeoutResponse:
                status_code = 504
                def json(self):
                    return {"message": "Gateway Timeout"}
            return TimeoutResponse()
    
    def get(self, endpoint, params=None, headers=None):
        url = f"{self.BASE_URL}{endpoint}"
        try:
            return self.session.get(url, params=params, headers=headers, timeout=self.timeout)
        except (ReadTimeout, ConnectTimeout) as e:
            class TimeoutResponse:
                status_code = 504
                def json(self):
                    return {"message": "Gateway Timeout"}
            return TimeoutResponse()
    
    def delete(self, endpoint, data=None, json=None, headers=None):
        url = f"{self.BASE_URL}{endpoint}"
        try:
            return self.session.delete(url, data=data, json=json, headers=headers, timeout=self.timeout)
        except (ReadTimeout, ConnectTimeout) as e:
            class TimeoutResponse:
                status_code = 504
                def json(self):
                    return {"message": "Gateway Timeout"}
            return TimeoutResponse()