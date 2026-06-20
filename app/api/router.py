# -*- coding: utf-8 -*-
"""
API 路由注册 - app/api/router.py

将所有 v1 路由统一注册到 /api/v1 前缀下。
"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.v1.health import router as health_router
from app.api.v1.system import router as system_router
from app.api.v1.data_demo import router as data_demo_router
from app.api.v1.external_project import router as external_project_router
from app.api.v1.db_demo import router as db_demo_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(health_router)
api_router.include_router(system_router)
api_router.include_router(data_demo_router)
api_router.include_router(external_project_router)
api_router.include_router(db_demo_router)
