# 项目结构说明

## 目录概览

```
app/                  - 应用核心代码
├── api/              - API 路由层
│   └── v1/           - v1 版本接口
├── core/             - 核心模块（配置、日志、响应、异常）
├── db/               - 数据库层
├── external/         - 外部项目适配层
├── schemas/          - Pydantic 数据模型
├── services/         - 业务逻辑层
└── utils/            - 工具函数

config/               - 配置文件目录
database/             - 数据库结构文件
docs/                 - 项目文档
prompts/              - AI 提示语文件
scripts/              - 脚本文件
logs/                 - 日志输出目录
tests/                - 测试文件
```

## 模块职责

### app/core/
- `config.py` - YAML 配置加载与 Pydantic 校验
- `logger.py` - Loguru 彩色日志初始化
- `response.py` - 统一响应结构
- `exceptions.py` - 自定义异常与全局异常处理器

### app/external/
- `market_metrics_lite.py` - Market_Metrics_Lite 项目引入适配层
- `external_project_checker.py` - 外部项目启动检查器

### app/db/
- `database.py` - 数据库配置管理
- `pgsql_util_adapter.py` - PGSQL_Util 隔离适配器
- `db_health_service.py` - 数据库健康检查服务

### app/api/v1/
- `health.py` - 健康检查接口
- `system.py` - 系统信息接口
- `data_demo.py` - Polars 数据示例接口
- `external_project.py` - 外部项目状态接口
- `db_demo.py` - 数据库操作接口
