# YOLOv8 物体检测示例项目

这是一个使用 YOLOv8 进行物体检测的完整示例项目。YOLOv8 是一个实时物体检测框架，具有出色的速度和精度。

## 功能特性

- ✅ 图像物体检测
- ✅ 视频物体检测
- ✅ 实时网络摄像头检测
- ✅ 支持多种模型尺寸 (nano, small, medium, large, xlarge)
- ✅ 高精度和高速度

## 项目结构

```
yolo-v8-demo/
├── detect.py           # 主要检测脚本
├── requirements.txt    # 项目依赖
├── README.md          # 项目文档
└── results/           # 检测结果输出目录
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

**注意**：首次安装可能需要几分钟，torch 库较大。

### 2. 运行物体检测

```bash
python detect.py
```

这会自动：
- 加载 YOLOv8 nano 模型（最轻量，~3MB）
- 下载示例图像
- 进行物体检测
- 保存带标注的结果图像

### 3. 使用自己的图像/视频

编辑 `detect.py`，取消注释相应的函数调用：

```python
# 检测你的图像
detect_image("your_image.jpg", model, conf=0.5)

# 检测视频
detect_video("your_video.mp4", model)

# 实时摄像头检测
detect_webcam(model)
```

## YOLOv8 模型选择

| 模型 | 大小 | mAP50 | 速度 |
|------|------|-------|------|
| Nano | 3.2M | 50.4 | 最快 ⚡ |
| Small | 27.0M | 57.2 | 快 |
| Medium | 91.4M | 61.0 | 中等 |
| Large | 258.1M | 63.9 | 慢 |
| XLarge | 668.1M | 65.0 | 最慢 |

更改模型只需修改：

```python
model = YOLO('yolov8m.pt')  # 使用 medium 模型
```

## 常用参数

```python
# conf: 置信度阈值 (0-1)，数值越高，检测越严格
# iou: IOU 阈值，用于非最大值抑制
# verbose: 是否打印详细信息

results = model(image, conf=0.5, iou=0.4, verbose=True)
```

## 输出结果

- 检测结果图像保存在当前目录，命名为 `result_*.jpg`
- 包含边界框、类别名称和置信度
- 可直接打开查看

## 常见应用

1. **安防监控**：实时人员检测和跟踪
2. **工业检测**：产品缺陷检测
3. **自动驾驶**：路上物体检测
4. **医学影像**：病灶检测
5. **农业**：作物病害识别

## 官方资源

- GitHub: https://github.com/ultralytics/ultralytics
- 文档: https://docs.ultralytics.com
- 模型: https://github.com/ultralytics/assets/releases

## 许可证

YOLOv8 采用 AGPL-3.0 许可证。

---

**开始探索 YOLOv8 的强大功能吧！** 🚀
