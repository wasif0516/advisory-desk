def test_register_success(client):
    res = client.post(
        "/auth/register",
        json={"email": "a@example.com", "full_name": "Rehan", "password": "password123"},
    )
    assert res.status_code == 201
    body = res.json()
    assert body["email"] == "a@example.com"
    assert "password" not in body
    assert "hashed_password" not in body


def test_register_duplicate_email(client):
    payload = {"email": "a@example.com", "full_name": "Rehan", "password": "password123"}
    client.post("/auth/register", json=payload)
    res = client.post("/auth/register", json=payload)
    assert res.status_code == 400


def test_register_short_password(client):
    res = client.post(
        "/auth/register",
        json={"email": "a@example.com", "full_name": "Rehan", "password": "123"},
    )
    assert res.status_code == 422


def test_login_wrong_password(client):
    client.post(
        "/auth/register",
        json={"email": "a@example.com", "full_name": "Rehan", "password": "password123"},
    )
    res = client.post("/auth/login", data={"username": "a@example.com", "password": "wrongpass"})
    assert res.status_code == 401


def test_me_requires_token(client):
    assert client.get("/auth/me").status_code == 401


def test_me_with_token(client, auth_headers):
    res = client.get("/auth/me", headers=auth_headers)
    assert res.status_code == 200
    assert res.json()["email"] == "test@example.com"