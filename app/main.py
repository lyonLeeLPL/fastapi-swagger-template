# -*- coding: utf-8 -*-
"""
FastAPI 主程序 - app/main.py

启动流程：
1. 加载配置
2. 初始化日志
3. 打印启动横幅
4. 检查外部项目（fail_fast）
5. 注册路由与异常处理器
6. 启动 Uvicorn

关闭时打印关闭日志。
"""

from __future__ import annotations

import sys

from fastapi import FastAPI
from fastapi.responses import ORJSONResponse, RedirectResponse
from loguru import logger

# ── 配置加载（最先执行，失败则终止） ──
from app.core.config import get_settings, print_startup_banner

settings = get_settings()

# ── 日志初始化 ──
from app.core.logger import setup_logger, print_startup_banner_log

setup_logger(settings)

# ── 打印启动横幅 ──
print_startup_banner(settings)
print_startup_banner_log(settings)

# ── 创建 FastAPI 实例 ──
app = FastAPI(
    title=settings.app.name,
    version=settings.app.version,
    description=settings.app.description,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    default_response_class=ORJSONResponse,
    debug=settings.app.debug,
)

# ── 注册全局异常处理器 ──
from app.core.exceptions import register_exception_handlers

register_exception_handlers(app)

# ── 注册路由 ──
from app.api.router import api_router

app.include_router(api_router)


# ── 根路径重定向到 Swagger ──
@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")


# ── 启动事件 ──
@app.on_event("startup")
async def startup_event():
    """应用启动事件"""
    logger.info("FastAPI 应用正在启动...")

    # 外部项目检查
    from app.external.external_project_checker import startup_check

    ok = startup_check(settings)
    if not ok:
        logger.critical("外部项目校验失败，正在终止启动...")
        sys.exit(1)

    # Swagger 地址
    host = settings.server.host if settings.server.host != "0.0.0.0" else "127.0.0.1"
    port = settings.server.port
    logger.info(f"Swagger 文档地址: http://{host}:{port}/docs")
    logger.info(f"ReDoc  文档地址: http://{host}:{port}/redoc")
    logger.info(f"OpenAPI JSON:   http://{host}:{port}/openapi.json")
    logger.info("FastAPI 应用启动完成")


# ── 关闭事件 ──
@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭事件"""
    logger.info("FastAPI 应用正在关闭...")
    logger.info("FastAPI 应用已关闭")


# ── 直接运行入口 ──
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.server.host,
        port=settings.server.port,
        reload=settings.server.reload,
    )
