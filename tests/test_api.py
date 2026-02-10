import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Тест health check"""
    response = client.get("/admin/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database"] == "connected"


def test_shorten_url():
    """Тест создания короткой ссылки"""
    response = client.post("/shorten", json={"url": "https://example.com"})
    assert response.status_code == 200
    
    data = response.json()
    assert "short_url" in data
    assert data["short_url"].startswith("http://localhost:8000/")


def test_shorten_and_redirect():
    """Тест полного цикла: создание и редирект"""
    response = client.post("/shorten", json={"url": "https://example.com/test"})
    assert response.status_code == 200
    
    short_url = response.json()["short_url"]
    code = short_url.split("/")[-1]
    
    redirect_response = client.get(f"/{code}", follow_redirects=False)
    assert redirect_response.status_code == 307
    assert redirect_response.headers["location"] == "https://example.com/test"


def test_redirect_not_found():
    """Тест редиректа несуществующего кода"""
    response = client.get("/nonexistent", follow_redirects=False)
    assert response.status_code == 404


def test_invalid_url():
    """Тест невалидного URL"""
    response = client.post("/shorten", json={"url": "not-a-url"})
    assert response.status_code == 422


def test_missing_url():
    """Тест запроса без URL"""
    response = client.post("/shorten", json={})
    assert response.status_code == 422


def test_multiple_urls():
    """Тест создания нескольких ссылок"""
    urls = ["https://example1.com", "https://example2.com", "https://example3.com"]
    codes = []
    
    for url in urls:
        response = client.post("/shorten", json={"url": url})
        assert response.status_code == 200
        
        short_url = response.json()["short_url"]
        code = short_url.split("/")[-1]
        codes.append(code)
    
    # Все коды должны быть разными
    assert len(set(codes)) == len(codes)


def test_code_format():
    """Тест формата генерируемого кода"""
    response = client.post("/shorten", json={"url": "https://example.com"})
    assert response.status_code == 200
    
    short_url = response.json()["short_url"]
    code = short_url.split("/")[-1]
    
    assert code.isalnum()