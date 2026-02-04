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

def test_reporte_salarios(client, token):
    response = client.get("/reporte/salarios?semana=0", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert "text/csv" in response.headers["Content-Type"]
    assert "Presupuesto total" in response.get_data(as_text=True)
