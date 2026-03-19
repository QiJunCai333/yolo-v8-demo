# YOLOv8 详细使用指南

## 📋 目录
1. [使用真实图像](#使用真实图像)
2. [调整置信度参数](#调整置信度参数)
3. [视频检测](#视频检测)
4. [摄像头实时检测](#摄像头实时检测)
5. [参数解释](#参数解释)

---

## 使用真实图像

### 方式 1：使用交互式脚本（推荐）

```bash
python interactive_detect.py
```

然后选择选项 `1` 进行图像检测，脚本会提示你输入图像路径。

### 方式 2：直接修改脚本

编辑 `detect.py`，找到最后的 `if __name__ == "__main__":` 部分：

```python
# 步骤1：将你的图像放入项目目录
# 例如：放入名为 "my_photo.jpg" 的照片

# 步骤2：修改这一行
detect_image("my_photo.jpg", model, conf=0.5)

# 步骤3：运行脚本
# python detect.py
```

### 方式 3：完整步骤

1. **准备图像文件**
   ```
   将你的照片（例如：photo.jpg, image.png）放到项目目录
   f:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\
   ```

2. **修改脚本**
   ```python
   # detect.py 最后改为：
   detect_image("photo.jpg", model, conf=0.5)
   ```

3. **运行检测**
   ```bash
   python detect.py
   ```

4. **查看结果**
   ```
   result_photo.jpg  # 带标注的结果图
   ```

---

## 调整置信度参数

### 什么是置信度？
- **conf**：检测框的置信度阈值（0-1）
- **0.1** = 低要求，检测多但可能有误检
- **0.5** = 平衡（默认）
- **0.9** = 高要求，只检测很有把握的物体

### 创建参数对比

编辑 `detect.py`，修改 `if __name__ == "__main__":` 部分：

```python
if __name__ == "__main__":
    print("加载 YOLOv8 模型...")
    model = YOLO('yolov8n.pt')
    print("模型加载完成！\n")
    
    # 对比不同的置信度
    image_path = "sample.jpg"  # 改成你的图像路径
    
    print("=" * 60)
    print("置信度对比实验")
    print("=" * 60)
    
    # 尝试不同的置信度值
    conf_values = [0.3, 0.5, 0.7, 0.9]
    
    for conf in conf_values:
        print(f"\n检测置信度: {conf}")
        print("-" * 40)
        detect_image(image_path, model, conf=conf)
```

### 参数调整建议

| 应用场景 | conf值 | 特点 |
|---------|-------|------|
| 自动驾驶 | 0.5-0.7 | 安全第一，宁可多检测 |
| 安防监控 | 0.6-0.8 | 减少误报 |
| 照片分析 | 0.5 | 平衡准确率和召回率 |
| 严格应用 | 0.8-0.95 | 只检测非常确定的物体 |

---

## 视频检测

### 方式 1：使用交互式脚本

```bash
python interactive_detect.py
```
选择选项 `2` 进行视频检测。

### 方式 2：命令行快速检测

编辑脚本最后部分：

```python
# 改为：
detect_video("your_video.mp4", model, conf=0.5)
```

然后运行：
```bash
python detect.py
```

### 完整步骤

1. **准备视频文件**
   ```
   将视频文件放入项目目录
   例如：video.mp4, test.avi, recording.mov
   ```

2. **创建视频检测脚本**
   新建文件 `detect_video.py`：

   ```python
   from ultralytics import YOLO
   
   # 加载模型
   model = YOLO('yolov8n.pt')
   
   # 视频路径
   video_path = "your_video.mp4"
   
   # 运行检测（处理整个视频）
   results = model(video_path, conf=0.5, verbose=False)
   
   # 输出会保存到 runs/detect/predict/ 目录
   print("视频处理完成！检查 runs/ 目录查看结果")
   ```

3. **运行检测**
   ```bash
   python detect_video.py
   ```

4. **查看结果**
   ```
   检测后的视频保存在：
   runs/detect/predict/your_video.mp4
   ```

---

## 摄像头实时检测

### 方式 1：使用交互式脚本（最简单）

```bash
python interactive_detect.py
```
选择选项 `3` 进行摄像头检测。

### 方式 2：直接运行

编辑 `detect.py` 最后部分：

```python
# 改为：
detect_webcam(model, conf=0.5)
```

然后运行：
```bash
python detect.py
```

### 完整步骤

1. **确保有摄像头**
   - USB 摄像头或笔记本内置摄像头

2. **运行摄像头检测**
   ```bash
   python interactive_detect.py
   ```
   选择 `3`

3. **操作说明**
   - **q** - 退出检测
   - **s** - 保存当前帧
   - **空格** - 暂停/继续

4. **查看保存的帧**
   ```
   webcam_frame_*.jpg  # 保存的帧
   ```

### 高级：调整摄像头参数

编辑 `detect.py` 中的 `detect_webcam` 函数：

```python
def detect_webcam(model, conf=0.5, time_limit=30):
    cap = cv2.VideoCapture(0)  # 0 = 默认摄像头
    
    # 调整分辨率
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    # 调整帧速率
    cap.set(cv2.CAP_PROP_FPS, 30)
```

---

## 参数解释

### detect() 函数参数

```python
results = model(
    image,                    # 图像路径或数组
    conf=0.5,                 # 置信度阈值 (0-1)
    iou=0.45,                 # IOU阈值，用于NMS去重
    max_det=300,              # 最多检测多少个物体
    imgsz=640,                # 输入图像尺寸
    verbose=False             # 是否打印详细信息
)
```

### 常用参数组合

```python
# 高精度模式（检测质量好，速度较慢）
model(image, conf=0.7, imgsz=1280)

# 高速模式（速度快，可能误检）
model(image, conf=0.3, imgsz=416)

# 平衡模式（推荐）
model(image, conf=0.5, imgsz=640)
```

### 模型尺寸选择

```python
YOLO('yolov8n.pt')   # Nano - 最快，准确率较低
YOLO('yolov8s.pt')   # Small - 速度快，准确率中等
YOLO('yolov8m.pt')   # Medium - 平衡模式（推荐）
YOLO('yolov8l.pt')   # Large - 准确率高，速度慢
YOLO('yolov8x.pt')   # XLarge - 最准确，最慢
```

---

## 📊 结果解读

### 输出结果示例

```
image 1/1 photo.jpg: 384x640
检测到 5 个物体:
  - person: 95.23%
  - person: 87.45%
  - dog: 78.90%
  - car: 65.34%
```

**解释：**
- `person: 95.23%` = 检测到人，置信度 95.23%
- `dog: 78.90%` = 检测到狗，置信度 78.90%
- `car: 65.34%` = 检测到车，置信度 65.34%

### 检测类别（YOLOv8 支持 80 类）

**常见类别：** person, car, truck, bus, bicycle, dog, cat, chair, table, phone, laptop 等

---

## 🚀 快速命令参考

```bash
# 1. 图像检测
python detect.py                    # 运行default脚本
python interactive_detect.py        # 运行交互式脚本

# 2. 自定义图像
python interactive_detect.py        # 选择选项1，输入路径

# 3. 对比不同置信度
# 编辑detect.py后运行

# 4. 视频检测
python interactive_detect.py        # 选择选项2

# 5. 摄像头实时检测
python interactive_detect.py        # 选择选项3
```

---

## ⚠️ 故障排除

| 问题 | 解决方案 |
|------|--------|
| 找不到图像文件 | 确保图像在项目目录，或使用绝对路径 |
| 摄像头无法打开 | 检查摄像头是否被其他应用占用，或尝试摄像头号 1, 2 等 |
| 内存不足 | 使用模型 nano/small，或降低 imgsz 参数 |
| 检测速度慢 | 使用 nano 模型，降低分辨率，增加 conf 值 |
| 误检过多 | 提高 conf 阈值（如 0.7 → 0.8） |

---

## 💡 进阶技巧

### 批量检测多个图像

```python
from pathlib import Path
image_dir = Path("images/")

for img in image_dir.glob("*.jpg"):
    print(f"检测: {img}")
    detect_image(str(img), model)
```

### 保存检测结果为CSV

```python
results = model(image)
for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        print(f"{result.names[class_id]},{confidence:.2f}")
```

---

现在你已准备好开始使用 YOLOv8！祝你使用愉快！ 🎉
