# 配置指南

## 配置文件

主配置文件：`config/settings.yaml`

参考示例：`config/settings.example.yaml`

## 配置项说明

### app
- `name` - 应用名称
- `version` - 应用版本
- `env` - 运行环境 (dev/staging/prod)
- `debug` - 调试模式

### server
- `host` - 监听地址
- `port` - 监听端口
- `reload` - 热重载（开发环境建议开启）

### log
- `level` - 日志级别
- `log_dir` - 日志目录
- `console_color` - 控制台彩色输出
- `file_enabled` - 文件日志开关

### database
- `enabled` - 数据库启用
- `use_external_pgsql_util` - 使用外部 PGSQL_Util

### external_projects
- `market_metrics_lite.enabled` - 外部项目启用
- `market_metrics_lite.project_root` - 项目根目录
- `market_metrics_lite.fail_fast` - 导入失败是否终止启动

## 环境变量覆盖

支持通过环境变量覆盖配置（优先级高于 YAML）：

| 环境变量 | 对应配置 |
|---------|---------|
| APP_ENV | app.env |
| APP_DEBUG | app.debug |
| SERVER_HOST | server.host |
| SERVER_PORT | server.port |
| DB_HOST | database.host |
| DB_PORT | database.port |
| DB_USER | database.username |
| DB_PASSWORD | database.password |
| DB_NAME | database.database |
