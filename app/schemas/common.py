# -*- coding: utf-8 -*-
"""通用响应 Schema"""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel


class UnifiedResponse(BaseModel):
    """统一响应结构"""
    success: bool
    code: int
    message: str
    data: Optional[Any] = None
    trace_id: Optional[str] = None
