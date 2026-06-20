# -*- coding: utf-8 -*-
"""
PGSQL_Util 适配器 - app/db/pgsql_util_adapter.py

功能：
- 新项目与旧项目 PGSQL_Util.py 之间的隔离层
- 业务 API 不直接 import PGSQL_Util
- 负责加载外部模块、检查可用函数、封装数据库操作
- 所有 SQL 执行均记录日志
- 只读 SQL 校验（仅允许 SELECT）

安全要求：
- execute_readonly_sql 只允许 SELECT
- 禁止 DROP、DELETE、UPDATE、INSERT、ALTER、TRUNCATE
- SQL 执行前记录日志
- SQL 执行失败记录异常堆栈
- 返回结果可 JSON 序列化

TODO: 根据实际 PGSQL_Util.py 的函数签名做进一步适配。
      当前已识别到的主要类/方法：
      - PostgreSqlPool: getConnect(), closeConnect(), closeAll(),
                        execute(), selectOne(), selectAll(),
                        select_data(), select_one_data(), ...
      - PGSQL_TBL_Util: get_raw_data(), insert_raw_datas(), ...
      - _load_db_config(): 从 database.ini 读取配置
"""

from __future__ import annotations

import re
from types import ModuleType
from typing import Any, Optional

from loguru import logger

from app.external.market_metrics_lite import get_pgsql_util_module, get_load_result

# ──────────────────────────────────────────────
#  危险 SQL 关键字（只读模式禁用）
# ──────────────────────────────────────────────
_DANGEROUS_KEYWORDS = re.compile(
    r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|TRUNCATE|CREATE|GRANT|REVOKE|MERGE)\b",
    re.IGNORECASE,
)

# 常见数据库方法名（用于自动检测）
_COMMON_METHOD_NAMES = [
    "query", "execute_query", "execute_sql", "select", "get_connection",
    "execute", "selectOne", "selectAll", "select_data", "select_one_data",
    "getConnect", "closeConnect", "closeAll",
    "insert_json_datas", "insert_json_data", "update_data", "delete_data",
]

# 常见类名
_COMMON_CLASS_NAMES = [
    "PostgreSqlPool", "PGSQL_TBL_Util",
]


def _is_safe_select_sql(sql: str) -> tuple[bool, str]:
    """
    检查 SQL 是否安全（仅 SELECT，无危险关键字）。

    :return: (安全, 原因)
    """
    stripped = sql.strip().upper()
    if not stripped.startswith("SELECT"):
        return False, "仅允许 SELECT 语句"
    match = _DANGEROUS_KEYWORDS.search(stripped)
    if match:
        return False, f"检测到危险关键字: {match.group(0)}"
    return True, "OK"


def _make_json_serializable(obj: Any) -> Any:
    """将不可 JSON 序列化的对象转换为可序列化形式"""
    if obj is None:
        return None
    if isinstance(obj, (str, int, float, bool)):
        return obj
    if isinstance(obj, bytes):
        return obj.hex()
    if isinstance(obj, memoryview):
        return bytes(obj).hex()
    if isinstance(obj, (list, tuple)):
        return [_make_json_serializable(item) for item in obj]
    if isinstance(obj, dict):
        return {str(k): _make_json_serializable(v) for k, v in obj.items()}
    return str(obj)


# ──────────────────────────────────────────────
#  公共 API
# ──────────────────────────────────────────────

def get_pgsql_util_status() -> dict:
    """获取 PGSQL_Util 模块导入状态"""
    load_result = get_load_result()
    module = get_pgsql_util_module()
    return {
        "module_imported": module is not None,
        "import_success": load_result.get("import_success", False),
        "import_module": load_result.get("import_module", ""),
        "error_message": load_result.get("error_message"),
    }


def test_pgsql_util_import() -> dict:
    """测试 PGSQL_Util 是否可导入（基于当前状态）"""
    module = get_pgsql_util_module()
    if module is None:
        return {
            "success": False,
            "message": "PGSQL_Util 模块未导入，请检查外部项目配置",
        }
    return {
        "success": True,
        "message": "PGSQL_Util 模块已成功导入",
        "module_name": getattr(module, "__name__", "unknown"),
        "module_file": getattr(module, "__file__", "unknown"),
    }


def list_pgsql_util_attrs() -> dict:
    """列出 PGSQL_Util 模块中所有公开属性"""
    module = get_pgsql_util_module()
    if module is None:
        return {
            "success": False,
            "message": "PGSQL_Util 模块未导入",
            "attrs": [],
        }
    attrs = [a for a in dir(module) if not a.startswith("_")]
    return {
        "success": True,
        "attrs": attrs,
        "count": len(attrs),
    }


def get_pgsql_util_adapter_status() -> dict:
    """获取适配器完整状态"""
    module = get_pgsql_util_module()
    load_result = get_load_result()

    if module is None:
        return {
            "module_imported": False,
            "module_path": None,
            "available_functions": [],
            "common_methods_found": [],
            "adapter_status": "未加载",
            "error_message": load_result.get("error_message"),
        }

    # 分析可用属性
    all_attrs = [a for a in dir(module) if not a.startswith("_")]

    # 检测已知类
    found_classes = []
    for cls_name in _COMMON_CLASS_NAMES:
        if hasattr(module, cls_name):
            found_classes.append(cls_name)

    # 检测 PostgreSqlPool 类的方法
    pool_methods = []
    PostgreSqlPool = getattr(module, "PostgreSqlPool", None)
    if PostgreSqlPool is not None:
        for method_name in _COMMON_METHOD_NAMES:
            if hasattr(PostgreSqlPool, method_name):
                pool_methods.append(f"PostgreSqlPool.{method_name}")

    return {
        "module_imported": True,
        "module_path": getattr(module, "__file__", None),
        "available_functions": all_attrs,
        "common_methods_found": found_classes + pool_methods,
        "adapter_status": "已加载",
        "error_message": None,
    }


def _get_postgresql_pool_class():
    """获取 PostgreSqlPool 类（若存在）"""
    module = get_pgsql_util_module()
    if module is None:
        return None
    return getattr(module, "PostgreSqlPool", None)


def test_database_connection() -> dict:
    """
    测试数据库连接（执行 SELECT 1 AS ok）。

    优先使用 PostgreSqlPool 类创建临时连接。

    TODO: 根据实际 PGSQL_Util.py 的使用方式调整连接创建逻辑。
          当前实现直接实例化 PostgreSqlPool，需要提供正确的连接参数。
    """
    from app.core.config import get_settings
    settings = get_settings()

    PostgreSqlPool = _get_postgresql_pool_class()
    if PostgreSqlPool is None:
        return {
            "success": False,
            "message": "PostgreSqlPool 类不可用，请确认 PGSQL_Util.py 已正确导入",
            "sql": "SELECT 1 AS ok",
        }

    db_cfg = settings.database
    logger.info(f"正在测试数据库连接: {db_cfg.host}:{db_cfg.port}/{db_cfg.database}")

    pool = None
    try:
        pool = PostgreSqlPool(
            host=db_cfg.host,
            user=db_cfg.username,
            password=db_cfg.password,
            database=db_cfg.database,
            port=db_cfg.port,
            min_connections=1,
            max_connections=2,
            application_name="fastapi_generic_backend:health_check",
        )

        # 使用 selectAll 执行 SELECT 1
        if hasattr(pool, "selectAll"):
            rows, columns = pool.selectAll("SELECT 1 AS ok")
            logger.info(f"数据库连接测试成功: rows={rows}, columns={columns}")
            return {
                "success": True,
                "message": "数据库连接测试成功",
                "sql": "SELECT 1 AS ok",
                "rows": _make_json_serializable(rows),
                "columns": _make_json_serializable(columns),
            }
        elif hasattr(pool, "selectOne"):
            result, columns = pool.selectOne("SELECT 1 AS ok")
            logger.info(f"数据库连接测试成功: result={result}, columns={columns}")
            return {
                "success": True,
                "message": "数据库连接测试成功",
                "sql": "SELECT 1 AS ok",
                "rows": _make_json_serializable(result),
                "columns": _make_json_serializable(columns),
            }
        else:
            return {
                "success": False,
                "message": "PostgreSqlPool 中未找到 selectAll 或 selectOne 方法",
                "sql": "SELECT 1 AS ok",
            }
    except Exception as exc:
        logger.exception(f"数据库连接测试失败: {exc}")
        return {
            "success": False,
            "message": f"数据库连接测试失败: {exc}",
            "sql": "SELECT 1 AS ok",
        }
    finally:
        if pool is not None and hasattr(pool, "closeAll"):
            try:
                pool.closeAll()
            except Exception:
                pass


def execute_readonly_sql(sql: str, params: Optional[dict] = None) -> dict:
    """
    执行只读 SQL（仅允许 SELECT）。

    :param sql: SQL 语句
    :param params: SQL 参数
    :return: 执行结果字典
    """
    # 安全检查
    safe, reason = _is_safe_select_sql(sql)
    if not safe:
        logger.warning(f"拒绝执行非 SELECT SQL: {reason} | SQL: {sql}")
        return {
            "success": False,
            "message": f"拒绝执行: {reason}",
            "sql": sql,
            "columns": [],
            "rows": [],
            "row_count": 0,
        }

    PostgreSqlPool = _get_postgresql_pool_class()
    if PostgreSqlPool is None:
        return {
            "success": False,
            "message": "PostgreSqlPool 类不可用",
            "sql": sql,
            "columns": [],
            "rows": [],
            "row_count": 0,
        }

    from app.core.config import get_settings
    settings = get_settings()
    db_cfg = settings.database

    logger.info(f"执行只读 SQL: {sql} | 参数: {params}")

    pool = None
    try:
        pool = PostgreSqlPool(
            host=db_cfg.host,
            user=db_cfg.username,
            password=db_cfg.password,
            database=db_cfg.database,
            port=db_cfg.port,
            min_connections=1,
            max_connections=2,
            application_name="fastapi_generic_backend:query",
        )

        if hasattr(pool, "selectAll"):
            # 将 params dict 转换为 tuple（psycopg2 格式）
            query_params = tuple(params.values()) if params else None
            rows, columns = pool.selectAll(sql, query_params)
            rows = _make_json_serializable(rows or [])
            columns = _make_json_serializable(columns or [])
            logger.info(f"SQL 执行成功，返回 {len(rows) if isinstance(rows, list) else 0} 行")
            return {
                "success": True,
                "message": "SQL 执行成功",
                "sql": sql,
                "columns": columns,
                "rows": rows,
                "row_count": len(rows) if isinstance(rows, list) else 0,
            }
        else:
            return {
                "success": False,
                "message": "PostgreSqlPool 中未找到 selectAll 方法",
                "sql": sql,
                "columns": [],
                "rows": [],
                "row_count": 0,
            }
    except Exception as exc:
        logger.exception(f"SQL 执行失败: {exc}\nSQL: {sql}")
        return {
            "success": False,
            "message": f"SQL 执行失败: {exc}",
            "sql": sql,
            "columns": [],
            "rows": [],
            "row_count": 0,
        }
    finally:
        if pool is not None and hasattr(pool, "closeAll"):
            try:
                pool.closeAll()
            except Exception:
                pass
