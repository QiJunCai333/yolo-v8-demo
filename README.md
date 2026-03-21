# YOLOv8 交互式目标检测项目

一个面向入门与演示的 YOLOv8 项目，支持图像检测、视频检测、摄像头实时检测，并提供一键启动脚本与交互式菜单。

## 功能特性

- 图像检测（彩色边框 + 类别 + 置信度）
- 视频检测（本地视频文件）
- 摄像头实时检测
- 置信度对比（0.3 / 0.5 / 0.7 / 0.9）
- 多模型切换（yolov8n/s/m/l/x）
- 一键启动（Windows / macOS / Linux）

## 效果预览图 / GIF

### 图像检测效果（示例）

![图像检测效果1](pictures_package/image_detection_results/result_3c0c1882e1381c1677298a507489e9f8_annotated.jpg)

![图像检测效果2](pictures_package/image_detection_results/result_group_1768755454441_1BC4LWiXMTyIF99g_annotated.jpg)

### 视频检测效果（示例）

![视频检测预览](pictures_package/image_detection_results/532287da0f6594323dadc03268b3c702_detection_preview.gif)

- 检测结果视频（MP4，下载）：
	[532287da0f6594323dadc03268b3c702_detection_result.mp4](pictures_package/image_detection_results/532287da0f6594323dadc03268b3c702_detection_result.mp4)

## 快速开始

### 方式一：一键启动（推荐）

Windows:

```bat
launch.bat
```

macOS / Linux:

```bash
./launch.sh
```

### 方式二：Python 直接启动

```bash
pip install -r requirements.txt
python launch.py
```

## 交互菜单功能

启动后可在菜单中选择：

1. 图像检测
2. 摄像头检测
3. 视频检测
4. 置信度对比
5. 模型选择
6. 项目信息

## 输出目录说明

- 图像检测结果：`pictures_package/image_detection_results/`
- 视频检测原始输出（Ultralytics）：`runs/detect/...`
- 项目示例视频（已整理）：`pictures_package/image_detection_results/`

## 示例视频

- 原始视频：`pictures_package/532287da0f6594323dadc03268b3c702_raw.mp4`
- 检测结果视频：`pictures_package/image_detection_results/532287da0f6594323dadc03268b3c702_detection_result.mp4`

## Git LFS 说明

本项目已启用 Git LFS 管理视频文件（`.mp4` / `.avi`）。

首次克隆建议执行：

```bash
git lfs install
git lfs pull
```

## 主要文件

```text
yolo-v8-demo/
├── interactive_detect.py        # 核心检测逻辑（图像/视频/摄像头）
├── launch.py                    # 交互式启动菜单
├── launch.bat                   # Windows 一键启动
├── launch.sh                    # macOS/Linux 一键启动
├── config.py                    # 配置项
├── logger.py                    # 日志
├── errors.py                    # 自定义异常
├── requirements.txt             # 依赖
├── tests/                       # 测试
└── pictures_package/            # 输入与结果资源
```

## 常用开发命令

```bash
# 运行测试
pytest -q

# 运行交互菜单
python launch.py
```

## 参考链接

- Ultralytics GitHub: https://github.com/ultralytics/ultralytics
- Ultralytics 文档: https://docs.ultralytics.com

## 许可证

YOLOv8 采用 AGPL-3.0 许可证，请在商用前确认合规要求。
