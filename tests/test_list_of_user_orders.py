import allure
from api.order_api import OrderApi
from consts import ErrorMessages


class TestListOfUserOrders:
    
    @allure.description("Получение списка заказов авторизованного пользователя")
    def test_success_get_user_orders(self, created_user, ingredients):
        order_body = {"ingredients": ingredients}
        OrderApi.create_order(created_user["token"], order_body)
        
        response = OrderApi.get_user_orders(created_user["token"])
        json_response = response.json()
        
        assert response.status_code == 200
        assert json_response["success"] == True
        assert "orders" in json_response
        assert isinstance(json_response["orders"], list)
        assert "total" in json_response
        assert isinstance(json_response["total"], int)
        assert "totalToday" in json_response
        assert isinstance(json_response["totalToday"], int)
        
        if len(json_response["orders"]) > 0:
            order = json_response["orders"][0]
            assert "_id" in order
            assert "ingredients" in order
            assert isinstance(order["ingredients"], list)
            assert "status" in order
            assert "number" in order
            assert isinstance(order["number"], int)
            assert "createdAt" in order
            assert "updatedAt" in order
    
    @allure.description("Нельзя получить список заказов без авторизации")
    def test_cannot_get_user_orders_without_authorization(self):
        response = OrderApi.get_user_orders("")
        json_response = response.json()
        
        assert response.status_code == 401
        assert json_response["success"] == False
        assert ErrorMessages.YOU_SHOULD_BE_AUTHORISED in json_response["message"]
