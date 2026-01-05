import allure
from api.order_api import OrderApi
from consts import ErrorMessages


class TestCreateOrder:
    
    @allure.description("Создание заказа авторизованным пользователем с валидными ингредиентами")
    def test_success_create_order(self, created_user, ingredients):
        order_body = {"ingredients": ingredients}
        response = OrderApi.create_order(created_user["token"], order_body)
        json_response = response.json()
        
        assert response.status_code == 200
        assert json_response["success"] == True
        assert "name" in json_response
        assert "order" in json_response
        assert "number" in json_response["order"]
        assert isinstance(json_response["order"]["number"], int)
    
    @allure.description("Нельзя создать заказ без ингредиентов")
    def test_cannot_create_order_without_ingredients(self, created_user):
        order_body = {}
        response = OrderApi.create_order(created_user["token"], order_body)
        json_response = response.json()
        
        assert response.status_code == 400
        assert json_response["success"] == False
        assert ErrorMessages.INGREDIENT_IDS_MUST_BE_PROVIDED in json_response["message"]
    
    @allure.description("Нельзя создать заказ с невалидным хешем ингредиента")
    def test_cannot_create_order_with_invalid_ingredient_hash(self, created_user):
        order_body = {"ingredients": ["invalid_hash_12345"]}
        response = OrderApi.create_order(created_user["token"], order_body)
        
        assert response.status_code == 500
    
    @allure.description("Создание заказа без авторизации")
    def test_cannot_create_order_without_authorization(self, ingredients):
        order_body = {"ingredients": ingredients}
        response = OrderApi.create_order("", order_body)
        json_response = response.json()
        
        assert response.status_code == 401 # Не очень понятно, почему тест возвращает 200, ведь через UI нельзя создать заказ без авторизации
        assert json_response["success"] == False
        assert ErrorMessages.YOU_SHOULD_BE_AUTHORISED in json_response["message"]

