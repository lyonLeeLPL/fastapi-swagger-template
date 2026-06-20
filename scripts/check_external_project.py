# -*- coding: utf-8 -*-
"""
外部项目检查脚本 - scripts/check_external_project.py

独立检查外部项目 Market_Metrics_Lite 的可用性。
"""

import sys
from pathlib import Path

# 添加项目根到 sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))


def check():
    print("=" * 50)
    print("  外部项目检查 - Market_Metrics_Lite")
    print("=" * 50)

    # 加载配置
    from app.core.config import get_settings
    settings = get_settings()
    cfg = settings.external_projects.market_metrics_lite

    print(f"  启用状态     : {cfg.enabled}")
    print(f"  项目根目录   : {cfg.project_root}")
    print(f"  mml_src 路径 : {cfg.mml_src_path}")
    print(f"  PGSQL_Util   : {cfg.pgsql_util_file}")
    print(f"  导入模块     : {cfg.import_module}")
    print(f"  fail_fast    : {cfg.fail_fast}")
    print()

    if not cfg.enabled:
        print("外部项目已禁用")
        sys.exit(0)

    # 检查路径
    root = Path(cfg.project_root)
    if not root.exists():
        print(f"[FAIL] 项目根目录不存在: {root}")
        sys.exit(1)
    print(f"  [OK] 项目根目录存在")

    src = Path(cfg.mml_src_path)
    if not src.exists():
        print(f"[FAIL] mml_src 目录不存在: {src}")
        sys.exit(1)
    print(f"  [OK] mml_src 目录存在")

    pgsql = Path(cfg.pgsql_util_file)
    if not pgsql.exists():
        print(f"[FAIL] PGSQL_Util.py 不存在: {pgsql}")
        sys.exit(1)
    print(f"  [OK] PGSQL_Util.py 存在")

    # 尝试导入
    import importlib
    sys.path.insert(0, str(src))
    try:
        mod = importlib.import_module(cfg.import_module)
        attrs = [a for a in dir(mod) if not a.startswith("_")]
        print(f"  [OK] 导入成功")
        print(f"  可用属性: {attrs}")
    except Exception as e:
        print(f"  [FAIL] 导入失败: {e}")
        sys.exit(1)

    print()
    print("检查结果: 全部通过")
    sys.exit(0)


if __name__ == "__main__":
    check()
