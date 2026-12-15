from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    res = client.get("/")
    print(res.json().get('message'))
    assert res.json().get('message') == "Welcome to my API! ;)"

def test_create_user():
    res = client.post("/users/", json={"email": "pancho@gmail.com", "password": "secreta123"})
    print(res.json())
    assert res.json().get('email') == "pancho@gmail.com"
    assert res.status_code == 201