import app as application

def test_home_page_returns_200():
    client = application.app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_health_endpoint():
    client = application.app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_add_student_rejects_empty_fields():
    client = application.app.test_client()
    response = client.post("/add", data={"name": "", "email": "", "department": ""})
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/")
