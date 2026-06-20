# 数据库目录

本目录维护 FastAPI Generic Backend 项目自有的数据库结构文件。

## 文件说明

| 文件 | 说明 |
|------|------|
| `schema.sql` | 表结构 DDL 定义 |
| `tables.md` | 表结构说明文档 |
| `migration_notes.md` | 数据库变更日志 |

## 注意事项

- 本项目主要通过外部 `PGSQL_Util.py` 访问 PostgreSQL 数据库
- 此处仅维护本项目自有的表结构（如日志表、任务表等）
- 生产环境执行 DDL 前请先备份数据
