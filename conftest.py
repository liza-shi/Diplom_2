import pytest

from api import StellarBurgersAPI
from helpers import generate_user_data


@pytest.fixture
def user_data():
    data = generate_user_data()
    cleanup_data = data.copy()

    yield data

    access_token = None

    login_response = StellarBurgersAPI.login_user({'email': cleanup_data['email'], 'password': cleanup_data['password']})

    if login_response.status_code == 200:
        access_token = login_response.json().get('accessToken')

    if access_token:
        StellarBurgersAPI.delete_user(access_token)


@pytest.fixture
def registered_user(user_data):
    response = StellarBurgersAPI.register_user(user_data)
    response_data = response.json()
    
    return {'user_data': user_data, 'access_token': response_data.get('accessToken')}


@pytest.fixture
def ingredient_ids():
    response = StellarBurgersAPI.get_ingredients()

    ingredients = response.json()['data']

    return [ingredients[0]['_id'], ingredients[1]['_id']]

