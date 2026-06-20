# 表结构说明

## app_system_log

系统日志表，记录应用运行时的日志信息。

| 字段 | 类型 | 说明 |
|------|------|------|
| id | BIGSERIAL | 主键，自增 |
| log_level | VARCHAR(20) | 日志级别 (INFO/WARNING/ERROR等) |
| module_name | VARCHAR(255) | 模块名称 |
| message | TEXT | 日志内容 |
| trace_id | VARCHAR(100) | 链路追踪ID |
| created_at | TIMESTAMP | 创建时间 |

## app_external_project_status

外部项目状态表，记录外部项目的加载状态。

| 字段 | 类型 | 说明 |
|------|------|------|
| id | BIGSERIAL | 主键，自增 |
| project_name | VARCHAR(255) | 项目名称 |
| project_root | TEXT | 项目根目录 |
| enabled | BOOLEAN | 是否启用 |
| import_success | BOOLEAN | 导入是否成功 |
| error_message | TEXT | 错误信息 |
| checked_at | TIMESTAMP | 检查时间 |

## app_task_record

任务记录表，记录异步任务的执行状态。

| 字段 | 类型 | 说明 |
|------|------|------|
| id | BIGSERIAL | 主键，自增 |
| task_name | VARCHAR(255) | 任务名称 |
| task_status | VARCHAR(50) | 任务状态 (pending/running/success/failed) |
| started_at | TIMESTAMP | 开始时间 |
| finished_at | TIMESTAMP | 结束时间 |
| result_message | TEXT | 结果消息 |
| created_at | TIMESTAMP | 创建时间 |
