# 🚀 YOLOv8 快速开始指南

## 三种使用方式

### 方式 1️⃣：交互式菜单（推荐新手）

**最简单的方式，就像用手机APP一样！**

```bash
python interactive_detect.py
```

然后按照菜单提示选择功能即可。

**优点：**
- ✅ 易操作，菜单引导
- ✅ 支持所有功能
- ✅ 无需修改代码

---

### 方式 2️⃣：直接修改脚本（适合固定任务）

编辑 `detect.py`：

```python
if __name__ == "__main__":
    model = YOLO('yolov8n.pt')
    
    # 改一行，运行一次
    detect_image("your_photo.jpg", model, conf=0.5)
```

```bash
python detect.py
```

**优点：**
- ✅ 简单快速
- ✅ 容易自动化

---

### 方式 3️⃣：编写自己的脚本（高级用户）

```python
from ultralytics import YOLO

model = YOLO('yolov8m.pt')  # 更精准的模型

# 检测图像
results = model('photo.jpg', conf=0.6)

# 处理结果
for result in results:
    for box in result.boxes:
        print(f"{result.names[int(box.cls)]} - 信心: {box.conf:.2%}")
```

---

## 📋 完整步骤示例

### 【任务】检测自己的照片

**步骤 1：准备照片**
```
将照片放到项目目录：
f:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\

例如：photo.jpg, my_picture.png
```

**步骤 2：运行交互式脚本**
```bash
python interactive_detect.py
```

**步骤 3：选择功能**
```
请选择 (0-6): 1    # 选择"1" - 检测图像
```

**步骤 4：输入文件路径**
```
请输入图像文件路径 (或输入 'list' 查看目录): photo.jpg
```

**步骤 5：设置置信度**
```
请输入置信度 (0-1, 默认 0.5): 0.5
```

**步骤 6：查看结果**
```
✓ 检测到 3 个物体

检测结果:
  1. person
     置信度: 95.23%
     位置: (100, 150) - (300, 450)
  
  ...

✓ 结果已保存到: result_photo.jpg
```

---

### 【任务】对比不同置信度

**用法：**
```bash
python interactive_detect.py
请选择 (0-6): 4    # 选择"4" - 置信度对比
请输入图像文件路径: photo.jpg
```

**结果：**
```
【conf = 0.3】
  检测到 8 个物体
    - person: 3
    - car: 2
    ...

【conf = 0.5】
  检测到 5 个物体
    - person: 2
    - car: 1
    ...

【conf = 0.7】
  检测到 2 个物体
    - person: 1
    - car: 1
```

**分析：**
- conf 越低 → 检测到的物体越多 → 误检也越多
- conf 越高 → 检测到的物体越少 → 准确率越高

---

### 【任务】实时摄像头检测

**用法：**
```bash
python interactive_detect.py
请选择 (0-6): 3    # 选择"3" - 摄像头实时检测
请输入置信度 (0-1, 默认 0.5): 0.5
```

**操作：**
- 按 `q` 退出
- 按 `s` 保存当前帧
- 按 `p` 暂停/继续

**查看结果：**
```
保存的帧文件：
  - webcam_frame_100.jpg
  - webcam_frame_200.jpg
  ...
```

---

### 【任务】视频检测

**步骤 1：准备视频**
```
放入项目目录：video.mp4
```

**步骤 2：运行检测**
```bash
python interactive_detect.py
请选择 (0-6): 2    # 选择"2" - 检测视频
请输入视频文件路径: video.mp4
```

**步骤 3：等待处理**
```
⏳ 正在处理... 这可能需要几分钟
(取决于视频长度和选择的模型)
```

**步骤 4：查看结果**
```
结果保存在：runs/detect/predict/
  - video.mp4  # 带标注的视频
```

---

## 🎛️ 参数调优指南

### 场景 1：检测小物体

```python
# 增加输入分辨率，使用更大的模型
model = YOLO('yolov8m.pt')  # 不用nano
results = model(image, conf=0.4, imgsz=1280)  # 更高分辨率
```

**结果：** 能检测到更小的物体，但速度会变慢

### 场景 2：减少误检

```python
# 提高置信度和IOU阈值
results = model(image, conf=0.8, iou=0.6)
```

**结果：** 只检测最确定的物体，误检少

### 场景 3：实时性优先（直播、视频流）

```python
# 使用最小模型，降低分辨率
model = YOLO('yolov8n.pt')
results = model(frame, conf=0.5, imgsz=416)
```

**结果：** 处理很快（>30fps)，准确率次优

### 场景 4：准确率优先（档案分析）

```python
# 使用最大模型，提高分辨率
model = YOLO('yolov8x.pt')
results = model(image, conf=0.7, imgsz=1280)
```

**结果：** 准确率最高，但速度慢

---

## ⚡ 你将学到

通过这些练习，你会理解：

1. **置信度的影响** - 为什么要调整它？
2. **模型选择** - 何时用nano vs medium vs large？
3. **分辨率和速度的权衡** - imgsz 参数的作用
4. **实时应用** - 如何在摄像头上应用YOLOv8
5. **视频处理** - 批量处理视频

---

## 🎓 学习路径

```
初级 (30分钟)
  ├─ 运行 detect.py 看基本功能
  └─ 用 interactive_detect.py 检测 sample.jpg

中级 (1小时)
  ├─ 检测自己的照片
  ├─ 调整置信度参数对比结果
  └─ 尝试不同的模型 (nano, small, medium)

高级 (2小时)
  ├─ 摄像头实时检测
  ├─ 视频检测和处理
  └─ 编写自己的脚本处理特定任务
```

---

## 📚 更多资源

- **官方文档：** https://docs.ultralytics.com
- **GitHub：** https://github.com/ultralytics/ultralytics
- **YOLOv8 类别列表：** 支持80种物体（人、车、狗、猫等）

---

## 💬 常见问题

**Q: 第一次运行很慢？**
A: 第一次需要下载模型文件（~6MB），国内可能较慢。之后就快了。

**Q: 摄像头检测没反应？**
A: 检查系统设置中摄像头是否被禁用，或在权限中启用。

**Q: 能检测多少种物体？**
A: YOLOv8 预训练模型支持 80 种（COCO数据集）。可以自己训练检测特定物体。

**Q: 如何提高精度？**
A: 提高 conf 参数、使用更大模型、或增加 imgsz。

---

现在就开始吧！祝你探索愉快！🚀
