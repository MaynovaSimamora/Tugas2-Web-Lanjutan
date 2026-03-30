from fastapi.testclient import TestClient
from main import app # Mengimpor aplikasi FastAPI 

client = TestClient(app)

# 1. Alur Autentikasi (Register/Login)
def test_register_user():
    response = client.post(
        "/register",
        json={"username": "testuser_geby", "password": "rahasia123", "role": "user"}
    )
    # Memastikan status sukses (200 OK atau 201 Created)
    assert response.status_code in [200, 201]

def test_login_user():
    response = client.post(
        "/login",
        data={"username": "testuser_geby", "password": "rahasia123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

# 2. Endpoint CRUD Operasional
def test_create_item():
    # Login dulu untuk mendapatkan token
    login_response = client.post("/login", data={"username": "testuser_geby", "password": "rahasia123"})
    token = login_response.json()["access_token"]
    
    # Menambahkan item baru (Helm Full Face) menggunakan token JWT
    response = client.post(
        "/items/",
        json={"name": "Helm Full Face", "description": "Helm motor aerodinamis"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Helm Full Face"

# 3. Pengujian RBAC (Access Denied)
def test_rbac_access_denied():
    # Login menggunakan akun dengan role 'user' biasa
    login_response = client.post("/login", data={"username": "testuser_geby", "password": "rahasia123"})
    token = login_response.json()["access_token"]
    
    # Mencoba mengakses endpoint yang butuh role 'admin' (misal: menghapus item)
    response = client.delete(
        "/items/1",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Memastikan aplikasi menolak akses (403 Forbidden / Access Denied)
    assert response.status_code == 403