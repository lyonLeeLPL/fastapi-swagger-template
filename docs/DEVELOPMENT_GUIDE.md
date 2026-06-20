# 开发指南

## 环境准备

1. Python 3.10+（推荐 3.12）
2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
3. 复制配置文件：
   ```bash
   cp config/settings.example.yaml config/settings.yaml
   ```
4. 修改 `config/settings.yaml` 中的外部项目路径

## 启动开发服务器

```bash
# 方式 1：使用 uvicorn 直接启动
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 方式 2：使用 Python 模块启动
python -m app.main

# 方式 3：使用脚本
scripts/run_dev.bat   # Windows
scripts/run_dev.sh    # Linux/Mac
```

## 访问文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

## 代码规范

- 使用中文日志输出
- 所有 API 返回统一响应结构
- 敏感信息必须脱敏
- 禁止使用 print，使用 loguru logger
- 业务代码不直接 import 外部项目模块

## 添加新 API

1. 在 `app/api/v1/` 下创建路由文件
2. 在 `app/services/` 下创建对应服务
3. 在 `app/schemas/` 下定义数据模型
4. 在 `app/api/router.py` 中注册路由

## 运行测试

```bash
pytest tests/ -v
```
