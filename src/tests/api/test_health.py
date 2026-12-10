from starlette.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {
        "success": True,
        "message": "OK",
        "data": {"status": "Healthy"},
    }


def test_unknown_route_returns_error_shape():
    response = client.get("/api/v1/does-not-exist")

    assert response.status_code == 404
    assert response.json()["success"] is False
    assert response.json()["code"] == "NOT_FOUND"
