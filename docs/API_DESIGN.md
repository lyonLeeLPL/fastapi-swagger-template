# API 设计规范

## 统一响应结构

所有 API 均返回以下结构：

```json
{
  "success": true,
  "code": 0,
  "message": "OK",
  "data": {},
  "trace_id": "optional-trace-id"
}
```

## 接口列表

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/health` | 健康检查 |
| GET | `/api/v1/system/info` | 系统信息 |
| GET | `/api/v1/system/config` | 脱敏配置 |
| GET | `/api/v1/data/demo` | Polars 示例数据 |
| GET | `/api/v1/external/market-metrics-lite/status` | MML 项目状态 |
| GET | `/api/v1/external/market-metrics-lite/pgsql-util/status` | PGSQL_Util 状态 |
| GET | `/api/v1/db/health` | 数据库健康检查 |
| POST | `/api/v1/db/query-readonly` | 只读 SQL 测试 |

## 错误码

| code | 说明 |
|------|------|
| 0 | 成功 |
| 400 | 业务异常 |
| 500 | 服务器内部错误 |

## 路径规范

- 使用 `/api/v1/` 前缀
- RESTful 风格
- 路径使用小写和短横线分隔
