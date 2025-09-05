import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Verifica que la app responde en la raíz (o un endpoint simple)."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_analyzer_endpoint_exists():
    """Verifica que el endpoint del analizador existe y responde algo."""
    response = client.post("/analyze", json={"content": "Esto es una prueba"})
    assert response.status_code in (200, 501)  # 200 si ya implementado, 501 si stub
