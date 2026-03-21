#!/bin/bash

# ============================================
# YOLOv8 交互式对象检测系统 - Unix/Linux/Mac启动脚本
# ============================================

echo ""
echo "===================================="
echo "🚀 YOLOv8 对象检测系统启动中..."
echo "===================================="
echo ""

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到Python"
    echo "请先安装Python 3.11+"
    exit 1
fi

# 检查是否在正确的目录
if [ ! -f "launch.py" ]; then
    echo "❌ 错误: launch.py 不存在"
    echo "请确保在 yolo-v8-demo 目录中运行此脚本"
    exit 1
fi

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "⚠️  未检测到虚拟环境，正在创建..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 检查依赖
echo "⏳ 检查依赖项..."
pip show ultralytics > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "📦 正在安装依赖..."
    pip install -r requirements.txt -q
fi

# 启动应用
echo ""
echo "✓ 准备就绪，启动应用..."
echo ""
python3 launch.py
