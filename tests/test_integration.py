import json
from tests.test_api import client

def test_full_flow(client):
    response = client.get('/api/products')
    assert response.status_code == 200

def test_sort_order(client):
    response = client.get('/api/products?sort=price_asc')
    data = json.loads(response.data)
    if data:
        prices = [item.get('price', 0) for item in data if 'price' in item]
        assert prices == sorted(prices)
    else:
        assert True