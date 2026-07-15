from fastapi.testclient import TestClient
from app.main import app

def test_get_customer():

    client = TestClient(app)

    response = client.get("/customers/1")

    assert response.status_code == 200