# -*- coding: utf-8 -*-
"""
配置读取模块 - app/core/config.py

功能：
- 从 config/settings.yaml 读取配置
- 使用 Pydantic v2 校验配置结构
- 支持环境变量覆盖
- 支持 Windows / Linux 路径统一处理
- 配置加载失败时立即终止启动
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Optional

import yaml
from pydantic import BaseModel, Field, field_validator


# ──────────────────────────────────────────────
#  项目根目录（config 的上一级即项目根）
# ──────────────────────────────────────────────
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent.parent
CONFIG_FILE: Path = PROJECT_ROOT / "config" / "settings.yaml"


# ──────────────────────────────────────────────
#  Pydantic 配置模型
# ──────────────────────────────────────────────
class AppConfig(BaseModel):
    name: str = "FastAPI Generic Backend"
    version: str = "0.1.0"
    description: str = ""
    env: str = "dev"
    debug: bool = False


class ServerConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = False


class LogConfig(BaseModel):
    level: str = "INFO"
    log_dir: str = "logs"
    console_color: bool = True
    file_enabled: bool = True
    file_rotation: str = "20 MB"
    file_retention: str = "14 days"


class DatabaseConfig(BaseModel):
    enabled: bool = False
    type: str = "postgresql"
    use_external_pgsql_util: bool = False
    host: str = "localhost"
    port: int = 5432
    username: str = "postgres"
    password: str = "postgres"
    database: str = "fastapi_generic_backend"


class MarketMetricsLiteConfig(BaseModel):
    enabled: bool = False
    project_root: str = ""
    mml_src_path: str = ""
    pgsql_util_file: str = ""
    import_module: str = "database.utils.PGSQL_Util"
    fail_fast: bool = True

    @field_validator("project_root", "mml_src_path", "pgsql_util_file", mode="before")
    @classmethod
    def _normalize_path(cls, v: str) -> str:
        """将反斜杠统一为正斜杠，并转为标准路径字符串"""
        if not v:
            return v
        return str(Path(v.replace("\\", "/")))


class ExternalProjectsConfig(BaseModel):
    market_metrics_lite: MarketMetricsLiteConfig = Field(default_factory=MarketMetricsLiteConfig)


class PolarsConfig(BaseModel):
    demo_enabled: bool = True
    default_date_format: str = "%Y-%m-%d"


class Settings(BaseModel):
    """完整应用配置"""
    app: AppConfig = Field(default_factory=AppConfig)
    server: ServerConfig = Field(default_factory=ServerConfig)
    log: LogConfig = Field(default_factory=LogConfig)
    database: DatabaseConfig = Field(default_factory=DatabaseConfig)
    external_projects: ExternalProjectsConfig = Field(default_factory=ExternalProjectsConfig)
    polars: PolarsConfig = Field(default_factory=PolarsConfig)


# ──────────────────────────────────────────────
#  配置加载与全局单例
# ──────────────────────────────────────────────
_settings: Optional[Settings] = None


def _apply_env_overrides(raw: dict) -> dict:
    """用环境变量覆盖部分配置（如存在则覆盖）"""
    env_map = {
        "APP_ENV":       ("app", "env"),
        "APP_DEBUG":     ("app", "debug"),
        "SERVER_HOST":   ("server", "host"),
        "SERVER_PORT":   ("server", "port"),
        "LOG_LEVEL":     ("log", "level"),
        "DB_HOST":       ("database", "host"),
        "DB_PORT":       ("database", "port"),
        "DB_USER":       ("database", "username"),
        "DB_PASSWORD":   ("database", "password"),
        "DB_NAME":       ("database", "database"),
    }
    for env_key, path in env_map.items():
        val = os.getenv(env_key)
        if val is None:
            continue
        section = raw
        for key in path[:-1]:
            section = section.setdefault(key, {})
        # 类型转换
        last_key = path[-1]
        if last_key in ("port",):
            val = int(val)
        elif last_key in ("debug", "enabled"):
            val = val.lower() in ("true", "1", "yes")
        section[last_key] = val
    return raw


def load_settings(config_path: Path | None = None) -> Settings:
    """
    加载并校验配置，失败时立即抛出异常，不静默降级。

    :param config_path: 可选，指定配置文件路径；默认为 config/settings.yaml
    :return: Settings 实例
    :raises SystemExit: 配置文件不存在或解析失败
    """
    cfg_path = config_path or CONFIG_FILE

    if not cfg_path.exists():
        print(f"[FATAL] 配置文件不存在: {cfg_path}", file=sys.stderr)
        print("请复制 config/settings.example.yaml 为 config/settings.yaml 后重试。", file=sys.stderr)
        sys.exit(1)

    try:
        with open(cfg_path, "r", encoding="utf-8") as f:
            raw: dict = yaml.safe_load(f) or {}
    except yaml.YAMLError as exc:
        print(f"[FATAL] 配置文件解析失败: {cfg_path}\n{exc}", file=sys.stderr)
        sys.exit(1)

    # 环境变量覆盖
    raw = _apply_env_overrides(raw)

    try:
        settings = Settings(**raw)
    except Exception as exc:
        print(f"[FATAL] 配置校验失败:\n{exc}", file=sys.stderr)
        sys.exit(1)

    return settings


def get_settings() -> Settings:
    """获取全局 Settings 单例（首次调用时加载）"""
    global _settings
    if _settings is None:
        _settings = load_settings()
    return _settings


def reload_settings(config_path: Path | None = None) -> Settings:
    """强制重新加载配置（测试用）"""
    global _settings
    _settings = load_settings(config_path)
    return _settings


def print_startup_banner(settings: Settings) -> None:
    """打印启动横幅信息（由 logger 模块调用时使用 loguru）"""
    mml = settings.external_projects.market_metrics_lite
    lines = [
        "",
        "=" * 60,
        f"  应用名称   : {settings.app.name}",
        f"  应用版本   : {settings.app.version}",
        f"  运行环境   : {settings.app.env}",
        f"  调试模式   : {settings.app.debug}",
        f"  监听地址   : {settings.server.host}:{settings.server.port}",
        f"  日志目录   : {settings.log.log_dir}",
        f"  日志级别   : {settings.log.level}",
        f"  数据库启用 : {settings.database.enabled}",
        f"  外部项目   : {mml.enabled}",
    ]
    if mml.enabled:
        lines.append(f"  MML 根目录 : {mml.project_root}")
        lines.append(f"  PGSQL_Util : {mml.pgsql_util_file}")
    lines.append("=" * 60)
    for line in lines:
        print(line)
