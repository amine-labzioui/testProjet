import requests

def test_create_user():
    payload = { "name": "John", "job": "QA Engineer" }
    response = requests.post("https://reqres.in/api/users", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data.get("name") == "John"
    assert "id" in data
