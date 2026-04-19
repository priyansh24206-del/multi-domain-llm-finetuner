from fastapi.testclient import TestClient

from backend.app import app


def test_health_endpoint():
    client = TestClient(app)
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json()['status'] == 'ok'


def test_predict_endpoint():
    client = TestClient(app)
    res = client.post('/predict', json={'prompt': 'hello', 'domain': 'finance'})
    assert res.status_code == 200
    assert 'response' in res.json()
