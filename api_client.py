import allure
import requests
from urls import Urls


class APIClient:
    
    def __init__(self, timeout=60):
        self.session = requests.Session()
        self.timeout = timeout
        self.base_url = Urls.BASE_URL
    
    def _get_url(self, endpoint):
        """Формирует полный URL из эндпоинта"""
        if endpoint.startswith('/'):
            return f"{self.base_url}{endpoint}"
        return f"{self.base_url}/{endpoint}"
    
    @allure.step("Отправка POST запроса на {endpoint}")
    def post(self, endpoint, data=None, json=None, headers=None):
        url = self._get_url(endpoint)
        allure.attach(f"URL: {url}", name="Request URL", attachment_type=allure.attachment_type.TEXT)
        if data:
            allure.attach(str(data), name="Request Data", attachment_type=allure.attachment_type.TEXT)
        if json:
            allure.attach(str(json), name="Request JSON", attachment_type=allure.attachment_type.TEXT)
        
        response = self.session.post(url, data=data, json=json, headers=headers, timeout=self.timeout)
        
        allure.attach(str(response.status_code), name="Response Status", attachment_type=allure.attachment_type.TEXT)
        allure.attach(response.text, name="Response Body", attachment_type=allure.attachment_type.TEXT)
        
        return response
    
    @allure.step("Отправка GET запроса на {endpoint}")
    def get(self, endpoint, params=None, headers=None):
        url = self._get_url(endpoint)
        allure.attach(f"URL: {url}", name="Request URL", attachment_type=allure.attachment_type.TEXT)
        if params:
            allure.attach(str(params), name="Request Params", attachment_type=allure.attachment_type.TEXT)
        
        response = self.session.get(url, params=params, headers=headers, timeout=self.timeout)
        
        allure.attach(str(response.status_code), name="Response Status", attachment_type=allure.attachment_type.TEXT)
        allure.attach(response.text, name="Response Body", attachment_type=allure.attachment_type.TEXT)
        
        return response
    
    @allure.step("Отправка DELETE запроса на {endpoint}")
    def delete(self, endpoint, data=None, json=None, headers=None):
        url = self._get_url(endpoint)
        allure.attach(f"URL: {url}", name="Request URL", attachment_type=allure.attachment_type.TEXT)
        
        response = self.session.delete(url, data=data, json=json, headers=headers, timeout=self.timeout)
        
        allure.attach(str(response.status_code), name="Response Status", attachment_type=allure.attachment_type.TEXT)
        allure.attach(response.text, name="Response Body", attachment_type=allure.attachment_type.TEXT)
        
        return response
    
    @allure.step("Отправка PUT запроса на {endpoint}")
    def put(self, endpoint, data=None, json=None, headers=None):
        url = self._get_url(endpoint)
        allure.attach(f"URL: {url}", name="Request URL", attachment_type=allure.attachment_type.TEXT)
        
        response = self.session.put(url, data=data, json=json, headers=headers, timeout=self.timeout)
        
        allure.attach(str(response.status_code), name="Response Status", attachment_type=allure.attachment_type.TEXT)
        allure.attach(response.text, name="Response Body", attachment_type=allure.attachment_type.TEXT)
        
        return response