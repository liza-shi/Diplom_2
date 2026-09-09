import allure

from api import StellarBurgersAPI
from data import (INVALID_INGREDIENT_HASH, INGREDIENTS_REQUIRED_MESSAGE)


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_authorization_success(self, registered_user, ingredient_ids):
        response = StellarBurgersAPI.create_order(ingredient_ids, registered_user['access_token'])

        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] is True
        assert 'order' in response_data
        assert 'number' in response_data['order']

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_authorization_success(self, ingredient_ids):
        response = StellarBurgersAPI.create_order(ingredient_ids)

        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] is True
        assert 'order' in response_data

    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients_success(self, ingredient_ids):
        response = StellarBurgersAPI.create_order(ingredient_ids)

        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] is True

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients_returns_error(self):
        response = StellarBurgersAPI.create_order([])

        response_data = response.json()

        assert response.status_code == 400
        assert response_data['success'] is False
        assert response_data['message'] == INGREDIENTS_REQUIRED_MESSAGE

    @allure.title('Создание заказа с неверным хешем ингредиента')
    def test_create_order_with_invalid_ingredient_hash_returns_error(self):
        response = StellarBurgersAPI.create_order(INVALID_INGREDIENT_HASH)

        assert response.status_code == 500