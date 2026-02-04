import pytest
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app


@pytest.fixture
def client():
    app.testing = True
    return app.test_client()

def test_login_ok(client):
    response = client.post("/login", json={"username": "admin", "password": "1234"})
    assert response.status_code == 200
    data = response.get_json()
    assert "token" in data

def test_login_fail(client):
    response = client.post("/login", json={"username": "admin", "password": "wrong"})
    assert response.status_code == 401
    data = response.get_json()
    assert data["error"] == "Credenciales inválidas"
