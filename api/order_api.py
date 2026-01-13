import allure
import requests
from urls import Urls

class OrderApi:
    @staticmethod
    @allure.step("Получение списка ингредиентов")
    def get_ingredients():
        return requests.get(Urls.GET_INGREDIENTS_URL)
    
    @staticmethod
    @allure.step("Создание заказа")
    def create_order(token, body):
        headers = {'Authorization': token}
        return requests.post(Urls.CREATE_ORDER_URL, json=body, headers=headers)
    
    @staticmethod
    @allure.step("Получение списка заказов пользователя")
    def get_user_orders(token):
        headers = {'Authorization': token}
        return requests.get(Urls.GET_LIST_OF_USER_ORDERS_URL, headers=headers)

