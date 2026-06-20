# -*- coding: utf-8 -*-
"""
项目检查脚本 - scripts/check_project.py

检查项目基本结构是否完整。
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "app/__init__.py",
    "app/main.py",
    "app/core/config.py",
    "app/core/logger.py",
    "app/core/response.py",
    "app/core/exceptions.py",
    "app/api/router.py",
    "app/external/market_metrics_lite.py",
    "app/db/pgsql_util_adapter.py",
    "config/settings.yaml",
    "pyproject.toml",
    "requirements.txt",
]

REQUIRED_DIRS = [
    "app",
    "app/api",
    "app/api/v1",
    "app/core",
    "app/external",
    "app/db",
    "app/services",
    "app/schemas",
    "app/utils",
    "config",
    "database",
    "docs",
    "prompts",
    "scripts",
    "tests",
]


def check():
    print("=" * 50)
    print("  FastAPI Generic Backend - 项目结构检查")
    print("=" * 50)

    errors = []

    # 检查目录
    for d in REQUIRED_DIRS:
        p = PROJECT_ROOT / d
        if p.exists() and p.is_dir():
            print(f"  [OK] 目录: {d}")
        else:
            print(f"  [FAIL] 目录缺失: {d}")
            errors.append(f"目录缺失: {d}")

    # 检查文件
    for f in REQUIRED_FILES:
        p = PROJECT_ROOT / f
        if p.exists() and p.is_file():
            print(f"  [OK] 文件: {f}")
        else:
            print(f"  [FAIL] 文件缺失: {f}")
            errors.append(f"文件缺失: {f}")

    print()
    if errors:
        print(f"检查结果: {len(errors)} 个问题")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    else:
        print("检查结果: 全部通过")
        sys.exit(0)


if __name__ == "__main__":
    check()
