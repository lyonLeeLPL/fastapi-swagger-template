# -*- coding: utf-8 -*-
"""外部项目模块测试"""

import pytest
from pathlib import Path


def test_external_project_config():
    """测试外部项目配置"""
    from app.core.config import get_settings
    settings = get_settings()
    mml = settings.external_projects.market_metrics_lite
    assert isinstance(mml.enabled, bool)
    assert isinstance(mml.project_root, str)


def test_market_metrics_lite_load():
    """测试外部项目加载"""
    from app.core.config import get_settings
    from app.external.market_metrics_lite import load, _reset_state

    _reset_state()
    settings = get_settings()
    result = load(settings)

    assert "project_name" in result
    assert result["project_name"] == "Market_Metrics_Lite"
    assert "enabled" in result
    assert "import_success" in result


def test_external_project_checker():
    """测试外部项目检查器"""
    from app.external.external_project_checker import check_all_external_projects
    results = check_all_external_projects()
    assert isinstance(results, list)
    assert len(results) >= 1
    assert results[0]["project_name"] == "Market_Metrics_Lite"


def test_pgsql_util_adapter_status():
    """测试 PGSQL_Util 适配器状态"""
    from app.db.pgsql_util_adapter import get_pgsql_util_adapter_status
    status = get_pgsql_util_adapter_status()
    assert "module_imported" in status
    assert "adapter_status" in status
