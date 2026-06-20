#!/bin/bash
# FastAPI Generic Backend - 开发服务器启动脚本 (Linux/Mac)
# =========================================================

echo "========================================"
echo "  FastAPI Generic Backend - Dev Server"
echo "========================================"

cd "$(dirname "$0")/.."

echo ""
echo "[INFO] 正在启动开发服务器..."
echo "[INFO] 配置文件: config/settings.yaml"
echo ""

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
