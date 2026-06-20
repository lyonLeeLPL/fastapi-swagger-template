# 外部项目集成指南

## 概述

本项目支持以"项目式依赖"方式引入本地已有项目 `Market_Metrics_Lite`，复用其 `PGSQL_Util.py` 数据库工具类。

## 配置

在 `config/settings.yaml` 中配置：

```yaml
external_projects:
  market_metrics_lite:
    enabled: true
    project_root: "C:/PycharmProjects/Market_Metrics_Lite"
    mml_src_path: "C:/PycharmProjects/Market_Metrics_Lite/mml_src"
    pgsql_util_file: "C:/PycharmProjects/Market_Metrics_Lite/mml_src/database/utils/PGSQL_Util.py"
    import_module: "database.utils.PGSQL_Util"
    fail_fast: true
```

## 启动校验流程

1. 检查 `project_root` 目录是否存在
2. 检查 `mml_src_path` 目录是否存在
3. 检查 `PGSQL_Util.py` 文件是否存在
4. 将 `mml_src_path` 添加到 `sys.path`
5. 使用 `importlib.import_module()` 导入模块
6. 如果 `fail_fast=true` 且导入失败，终止启动

## 调用方式

业务代码通过 `app/db/pgsql_util_adapter.py` 调用，不直接 import 外部模块。

## 状态查询 API

- `GET /api/v1/external/market-metrics-lite/status`
- `GET /api/v1/external/market-metrics-lite/pgsql-util/status`
