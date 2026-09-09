import allure
import requests

from urls import (REGISTER_USER_URL, LOGIN_USER_URL, USER_URL, INGREDIENTS_URL, ORDERS_URL)


class StellarBurgersAPI:

    @staticmethod
    @allure.step('Зарегистрировать пользователя')
    def register_user(user_data):
        return requests.post(REGISTER_USER_URL, json=user_data)

    @staticmethod
    @allure.step('Авторизовать пользователя')
    def login_user(login_data):
        return requests.post(LOGIN_USER_URL, json=login_data)

    @staticmethod
    @allure.step('Удалить пользователя')
    def delete_user(access_token):
        return requests.delete(USER_URL, headers={'Authorization': access_token})

    @staticmethod
    @allure.step('Получить список ингредиентов')
    def get_ingredients():
        return requests.get(INGREDIENTS_URL)

    @staticmethod
    @allure.step('Создать заказ')
    def create_order(ingredients, access_token=None):
        headers = None

        if access_token:
            headers = {'Authorization': access_token}

        return requests.post(ORDERS_URL, json={'ingredients': ingredients}, headers=headers)