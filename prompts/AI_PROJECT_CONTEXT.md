# AI 项目上下文

## 项目简介
FastAPI Generic Backend - 通用 FastAPI 后端模板项目，支持 Polars 数据处理、YAML 配置、彩色日志、外部项目集成。

## 技术栈
- Python 3.10+
- FastAPI 0.137.2
- Pydantic v2
- Polars
- Loguru
- PostgreSQL (via psycopg2)
- PyYAML

## 核心特性
- 统一响应结构 (success/code/message/data/trace_id)
- YAML 配置管理
- 彩色日志输出
- 外部项目动态引入 (Market_Metrics_Lite / PGSQL_Util)
- 数据库适配器层隔离
- 只读 SQL 安全执行

## 项目结构
- `app/` - 应用核心
- `config/` - 配置文件
- `database/` - 数据库结构
- `docs/` - 文档
- `prompts/` - AI 提示语
- `scripts/` - 脚本
- `tests/` - 测试
