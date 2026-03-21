@echo off
REM ============================================
REM YOLOv8 交互式对象检测系统 - Windows启动脚本
REM ============================================

setlocal enabledelayedexpansion

REM 改变到脚本所在目录
cd /d "%~dp0"

echo.
echo ====================================
echo 🚀 YOLOv8 对象检测系统启动中...
echo ====================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到Python
    echo 请先安装Python 3.11+
    pause
    exit /b 1
)

REM 检查是否在正确的目录
if not exist "launch.py" (
    echo ❌ 错误: launch.py 不存在
    echo 请确保在 yolo-v8-demo 目录中运行此脚本
    pause
    exit /b 1
)

REM 检查虚拟环境
if not exist ".venv" (
    echo ⚠️  未检测到虚拟环境，正在创建...
    python -m venv .venv
)

REM 激活虚拟环境
call .venv\Scripts\activate.bat

REM 检查依赖
echo ⏳ 检查依赖项...
pip show ultralytics >nul 2>&1
if errorlevel 1 (
    echo 📦 正在安装依赖...
    pip install -r requirements.txt -q
)

REM 启动应用
echo.
echo ✓ 准备就绪，启动应用...
echo.
python launch.py

pause
