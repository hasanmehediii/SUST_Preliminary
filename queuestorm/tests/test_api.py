import pytest
import json
import os
from fastapi.testclient import TestClient
from app.main import app
from app.models import CaseType, Severity, Department

client = TestClient(app)

def load_test_cases():
    file_path = os.path.join(os.path.dirname(__file__), "test_cases.json")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

test_cases = load_test_cases()

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0.0"}

@pytest.mark.parametrize("case", test_cases)
def test_sort_ticket(case):
    payload = {
        "ticket_id": case["ticket_id"],
        "channel": case["channel"],
        "locale": case["locale"],
        "message": case["message"]
    }
    
    response = client.post("/sort-ticket", json=payload)
    assert response.status_code == 200
    data = response.json()
    
    assert data["ticket_id"] == case["ticket_id"]
    assert data["case_type"] == case["expected"]
    
    # Check severity logic mapping
    if data["case_type"] == CaseType.phishing_or_social_engineering:
        assert data["severity"] == Severity.critical
    elif data["case_type"] == CaseType.wrong_transfer:
        assert data["severity"] == Severity.high
        
    # Check safety rule
    assert "otp" not in data["agent_summary"].lower()
    assert "pin" not in data["agent_summary"].lower()
    assert "password" not in data["agent_summary"].lower()
    
    # Check confidence is between 0 and 1
    assert 0 <= data["confidence"] <= 1
