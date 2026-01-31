def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={"email": "newuser@example.com", "password": "securepassword"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert "id" in data
    assert data["role"] == "user"  # Default role

def test_login_user(client):
    # First register
    client.post(
        "/auth/register",
        json={"email": "loginuser@example.com", "password": "securepassword"}
    )
    
    # Then login
    response = client.post(
        "/auth/login",
        data={"username": "loginuser@example.com", "password": "securepassword"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_invalid_password(client):
    client.post(
        "/auth/register",
        json={"email": "wrongpass@example.com", "password": "securepassword"}
    )
    
    response = client.post(
        "/auth/login",
        data={"username": "wrongpass@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
