import pytest
import json
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_products_endpoint(client):
    response = client.get('/api/products')
    assert response.status_code == 200


def test_products_returns_list(client):
    response = client.get('/api/products')
    data = json.loads(response.data)
    assert isinstance(data, list)


def test_sort_order(client):
    response = client.get('/api/products?sort=price_asc')
    data = json.loads(response.data)
    prices = [item['price'] for item in data]
    assert prices == sorted(prices)
