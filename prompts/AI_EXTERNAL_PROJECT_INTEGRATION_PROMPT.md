# AI 外部项目集成提示语

## 任务
管理 FastAPI Generic Backend 与外部项目 Market_Metrics_Lite 的集成。

## 核心文件
- `app/external/market_metrics_lite.py` - 外部项目加载适配层
- `app/external/external_project_checker.py` - 启动检查器
- `app/db/pgsql_util_adapter.py` - PGSQL_Util 适配器

## 规则
1. 不复制外部项目源码
2. 不修改外部项目源码
3. 路径通过 `config/settings.yaml` 配置
4. 启动时校验路径和导入
5. `fail_fast=true` 时导入失败必须终止启动
6. 业务代码通过适配器层调用，不直接 import
7. 使用 `dir()` 和 `hasattr()` 做安全检查
8. 导入结果输出中文日志
