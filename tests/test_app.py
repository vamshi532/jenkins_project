import pytest
from src.app import create_app

@pytest.fixture
def app():
    app = create_app()
    app.config.update({"TESTING": True})
    return app

@pytest.fixture
def client(app):
    return app.test_client()

def test_index(client):
    res = client.get('/')
    assert res.status_code == 200
    assert b"Automated CI Pipeline Demo" in res.data

def test_greet_default(client):
    res = client.get('/api/greet')
    assert res.status_code == 200
    assert res.is_json
    assert res.get_json() == {'message': 'Hello, Guest!'}

def test_greet_name(client):
    res = client.get('/api/greet?name=Vamshi')
    assert res.status_code == 200
    assert res.is_json
    assert res.get_json() == {'message': 'Hello, Vamshi!'}

def test_health(client):
    res = client.get('/health')
    assert res.status_code == 200
    assert res.is_json
    assert res.get_json() == {'status': 'ok'}
