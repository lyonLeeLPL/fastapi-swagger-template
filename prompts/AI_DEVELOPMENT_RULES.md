# AI 开发规则

## 编码规范
1. 使用 Python 3.10+ 语法，优先使用 type hints
2. 日志使用 Loguru logger，禁止 print()
3. 所有日志输出使用中文
4. API 返回统一响应结构
5. 敏感信息必须脱敏
6. 业务代码不直接 import 外部项目模块

## 文件组织
1. 路由放 `app/api/v1/`
2. 业务逻辑放 `app/services/`
3. 数据模型放 `app/schemas/`
4. 数据库操作通过 `app/db/pgsql_util_adapter.py`
5. 外部项目交互通过 `app/external/`

## 异常处理
1. 使用自定义异常类 (AppException 及其子类)
2. 所有异常必须记录日志
3. 数据库异常使用 `logger.exception()` 记录堆栈
4. 不允许静默失败

## 安全
1. 只读 SQL 必须校验（禁止 DROP/DELETE/UPDATE/INSERT/ALTER/TRUNCATE）
2. 数据库密码在 API 返回时必须脱敏
3. 日志中不得输出敏感信息
