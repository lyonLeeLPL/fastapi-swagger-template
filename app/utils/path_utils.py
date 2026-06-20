# -*- coding: utf-8 -*-
"""路径工具 - app/utils/path_utils.py"""

from __future__ import annotations

from pathlib import Path


def normalize_path(raw: str) -> Path:
    """
    将字符串路径统一转换为标准 Path 对象。

    - 反斜杠转正斜杠
    - 去除首尾空格
    - 返回绝对路径（若已是绝对路径则直接解析）
    """
    cleaned = raw.strip().replace("\\", "/")
    p = Path(cleaned)
    return p.resolve() if p.is_absolute() else p


def ensure_dir(path: Path) -> Path:
    """确保目录存在，不存在则创建"""
    path.mkdir(parents=True, exist_ok=True)
    return path


def check_file_exists(path: Path, label: str = "文件") -> tuple[bool, str]:
    """检查文件是否存在，返回 (存在, 描述)"""
    if path.exists() and path.is_file():
        return True, f"{label} 存在: {path}"
    return False, f"{label} 不存在: {path}"


def check_dir_exists(path: Path, label: str = "目录") -> tuple[bool, str]:
    """检查目录是否存在，返回 (存在, 描述)"""
    if path.exists() and path.is_dir():
        return True, f"{label} 存在: {path}"
    return False, f"{label} 不存在: {path}"
