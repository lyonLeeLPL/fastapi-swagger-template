# -*- coding: utf-8 -*-
"""配置模块测试"""

import pytest
from pathlib import Path


def test_config_file_exists():
    """测试配置文件存在"""
    config_path = Path(__file__).resolve().parent.parent / "config" / "settings.yaml"
    assert config_path.exists(), f"配置文件不存在: {config_path}"


def test_load_settings():
    """测试配置加载"""
    from app.core.config import load_settings
    settings = load_settings()
    assert settings.app.name
    assert settings.app.version
    assert settings.server.port > 0


def test_settings_pydantic_validation():
    """测试配置 Pydantic 校验"""
    from app.core.config import Settings
    s = Settings()
    assert s.app.name == "FastAPI Generic Backend"
    assert s.server.port == 8000


def test_env_override():
    """测试环境变量覆盖"""
    import os
    os.environ["APP_ENV"] = "test"
    try:
        from app.core.config import load_settings
        settings = load_settings()
        assert settings.app.env == "test"
    finally:
        os.environ.pop("APP_ENV", None)
