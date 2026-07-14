import pytest
from main import app

def test_usgs_health_check(client):
    response = client.get("/api/v1/usgs/healthcheck/usgshealthcheck")
    assert response.status_code == 200,"Health Check FAILED!"
    