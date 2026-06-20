# FastAPI Generic Backend

通用 FastAPI 后端项目模板，支持 Polars 数据处理、YAML 配置、彩色日志、外部项目集成（Market_Metrics_Lite / PGSQL_Util）。

## 特性

- **FastAPI 0.137.2** - 最新稳定版
- **Pydantic v2** - 配置校验与数据模型
- **Polars** - 高性能数据处理
- **Loguru** - 彩色日志输出
- **YAML 配置** - 灵活的配置管理
- **外部项目集成** - 动态引入 Market_Metrics_Lite 的 PGSQL_Util
- **统一响应结构** - 所有 API 返回标准格式
- **安全 SQL** - 只读 SQL 执行校验
- **Swagger 文档** - 内置 API 文档

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 复制并修改配置
cp config/settings.example.yaml config/settings.yaml

# 启动开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 项目结构

详见 [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md)

## 许可证

MIT
