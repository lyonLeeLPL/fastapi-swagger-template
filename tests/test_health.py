# -*- coding: utf-8 -*-
"""健康检查接口测试"""

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    from app.main import app
    return TestClient(app)


def test_health_check(client):
    """测试健康检查接口"""
    resp = client.get("/api/v1/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["success"] is True
    assert data["code"] == 0
    assert "status" in data["data"]
    assert data["data"]["status"] == "healthy"
    assert "version" in data["data"]
    assert "current_time" in data["data"]
