import pytest
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app


@pytest.fixture
def client():
    app.testing = True
    return app.test_client()

@pytest.fixture
def token(client):
    response = client.post("/login", json={"username": "admin", "password": "1234"})
    return response.get_json()["token"]

def test_obtener_empleados(client, token):
    response = client.get("/empleados", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.get_json()
    assert "empleados" in data
    assert "total" in data
