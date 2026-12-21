from app import app


def test_home_page():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello, World!" in response.data
    assert b"Version 1.0.0" in response.data