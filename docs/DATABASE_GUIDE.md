# 数据库指南

## 概述

本项目主要通过外部 `PGSQL_Util.py`（来自 Market_Metrics_Lite 项目）访问 PostgreSQL 数据库。

## PGSQL_Util 核心类

### PostgreSqlPool
- `getConnect()` - 获取连接和游标
- `closeConnect(conn, cursor)` - 归还连接
- `execute(sql, value)` - 执行增删改
- `selectOne(sql, params)` - 查询单行
- `selectAll(sql, params)` - 查询多行
- `select_data(table, columns, condition, order_by, limit)` - 便捷查询
- `insert_json_data(table, json_data)` - 插入单行
- `update_data(table, set_values, condition)` - 更新数据

## 使用规范

1. 业务代码必须通过 `app/db/pgsql_util_adapter.py` 访问数据库
2. 不直接 import `PGSQL_Util` 模块
3. 只读 SQL 必须通过 `execute_readonly_sql()` 执行
4. 禁止通过 API 执行危险 SQL（DROP/DELETE/UPDATE/INSERT/ALTER/TRUNCATE）

## 连接配置

在 `config/settings.yaml` 的 `database` 节点配置连接参数。
