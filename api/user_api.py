import requests
from urls import Urls

class UserApi:
    @staticmethod
    def create_user(body):
        return requests.post(Urls.CREATE_USER_URL, json=body)
    
    @staticmethod
    def login_user(body):
        return requests.post(Urls.LOGIN_USER_URL, json=body)
    
    @staticmethod
    def change_user(token, body):
        headers = {'Authorization': token}
        return requests.patch(Urls.CHANGE_USER_URL, json=body, headers=headers)
    
    @staticmethod
    def delete_user(token):
        headers = {'Authorization': token}
        return requests.delete(Urls.DELETE_USER_URL, headers=headers)