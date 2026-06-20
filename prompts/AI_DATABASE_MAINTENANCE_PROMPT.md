# AI 数据库维护提示语

## 任务
维护 FastAPI Generic Backend 项目的数据库结构文件。

## 规则
1. 所有表结构定义在 `database/schema.sql`
2. 表说明文档在 `database/tables.md`
3. 变更记录在 `database/migration_notes.md`
4. 表名以 `app_` 开头
5. 必须有 `created_at` 时间戳字段
6. 主键使用 `BIGSERIAL`
7. 必须创建合适的索引
