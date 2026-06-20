-- FastAPI Generic Backend - 数据库结构定义
-- ==========================================
-- 说明：本项目主要通过外部 PGSQL_Util.py 访问数据库，
--       此处维护本项目自有表结构。

-- 系统日志表
CREATE TABLE IF NOT EXISTS app_system_log (
    id BIGSERIAL PRIMARY KEY,
    log_level VARCHAR(20) NOT NULL,
    module_name VARCHAR(255),
    message TEXT NOT NULL,
    trace_id VARCHAR(100),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 外部项目状态表
CREATE TABLE IF NOT EXISTS app_external_project_status (
    id BIGSERIAL PRIMARY KEY,
    project_name VARCHAR(255) NOT NULL,
    project_root TEXT NOT NULL,
    enabled BOOLEAN NOT NULL DEFAULT TRUE,
    import_success BOOLEAN NOT NULL DEFAULT FALSE,
    error_message TEXT,
    checked_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 任务记录表
CREATE TABLE IF NOT EXISTS app_task_record (
    id BIGSERIAL PRIMARY KEY,
    task_name VARCHAR(255) NOT NULL,
    task_status VARCHAR(50) NOT NULL,
    started_at TIMESTAMP,
    finished_at TIMESTAMP,
    result_message TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 索引
CREATE INDEX IF NOT EXISTS idx_system_log_level ON app_system_log(log_level);
CREATE INDEX IF NOT EXISTS idx_system_log_created ON app_system_log(created_at);
CREATE INDEX IF NOT EXISTS idx_task_record_status ON app_task_record(task_status);
