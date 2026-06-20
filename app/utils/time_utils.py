# -*- coding: utf-8 -*-
"""时间工具 - app/utils/time_utils.py"""

from __future__ import annotations

from datetime import datetime, timezone, timedelta

# 北京时区
CST = timezone(timedelta(hours=8))


def now_cst() -> datetime:
    """返回当前北京时间（带时区）"""
    return datetime.now(CST)


def now_cst_str(fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """返回当前北京时间的字符串"""
    return now_cst().strftime(fmt)


def utc_now() -> datetime:
    """返回当前 UTC 时间"""
    return datetime.now(timezone.utc)
