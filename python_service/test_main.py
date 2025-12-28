from fastapi.testclient import TestClient
import pytest
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "Python AI Service"}

def test_analyze_sales_query():
    payload = {
        "store_id": "test-store",
        "question": "How are my sales performing?",
        "access_token": "mock-token"
    }
    response = client.post("/analyze", json=payload)
    assert response.status_code == 200
    
    data = response.json()
    assert "answer" in data
    assert "analysis_details" in data
    assert data["analysis_details"]["confidence"] == "high"
    
    assert data["analysis_details"]["confidence"] == "high"
    raw_data = data["analysis_details"]["raw_data"]
    headers = raw_data.get("headers", [])
    assert "Sales" in headers

def test_analyze_inventory_query():
    payload = {
        "store_id": "test-store",
        "question": "Which products have low inventory?",
        "access_token": "mock-token"
    }
    response = client.post("/analyze", json=payload)
    assert response.status_code == 200
    
    data = response.json()
    raw_data = data["analysis_details"]["raw_data"]
    headers = raw_data.get("headers", [])
    assert "Stock" in headers

def test_analyze_customers_query():
    payload = {
        "store_id": "test-store",
        "question": "Who are my top repeat customers?",
        "access_token": "mock-token"
    }
    response = client.post("/analyze", json=payload)
    assert response.status_code == 200
    
    data = response.json()
    raw_data = data["analysis_details"]["raw_data"]
    headers = raw_data.get("headers", [])
    assert "Spent" in headers

def test_invalid_payload():
    payload = {
        "store_id": "test-store"
    }
    response = client.post("/analyze", json=payload)
    assert response.status_code == 422
