# 📚 YOLOv8 完整教程 - 三大任务详细步骤

## 目录
1. [任务 1️⃣：检测真实图像](#任务1--检测真实图像)
2. [任务 2️⃣：调整置信度参数对比](#任务2--调整置信度参数对比)
3. [任务 3️⃣：视频和摄像头检测](#任务3--视频和摄像头检测)

---

## 任务 1️⃣ ：检测真实图像

### 最简单方式（推荐）

**脚本：** `interactive_detect.py`

```bash
python interactive_detect.py
```

然后按照菜单操作：

```
请选择 (0-6): 1        # 选择选项 1 - 图像检测
请输入图像文件路径 (或输入 'list' 查看目录): photo.jpg
请输入置信度 (0-1, 默认 0.5): 0.5
```

**输出示例：**

```
📸 正在检测图像: photo.jpg
   置信度: 0.5
────────────────────────────

✓ 检测到 5 个物体

检测结果:
  1. person
     置信度: 95.23%
     位置: (100, 150) - (300, 450)
  
  2. person
     置信度: 87.45%
     位置: (400, 200) - (550, 480)
  
  3. dog
     置信度: 78.90%
     位置: (600, 300) - (750, 450)

✓ 结果已保存到: result_photo.jpg
```

### 详细步骤

#### 步骤 1：准备你的照片

```
将照片复制到项目目录：
F:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\

例如：
  - photo.jpg
  - my_picture.png
  - vacation.jpg
```

#### 步骤 2：打开终端

```bash
# 进入项目目录
cd F:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo
```

#### 步骤 3：运行交互式脚本

```bash
python interactive_detect.py
```

#### 步骤 4：按菜单提示操作

```
🎯 YOLOv8 物体检测工具 - 主菜单
────────────────────────────
选择功能:
  1️⃣  - 检测图像 (Image Detection)          ← 选择这个
  2️⃣  - 检测视频 (Video Detection)
  3️⃣  - 摄像头实时检测 (Webcam Detection)
  4️⃣  - 置信度对比 (Confidence Comparison)
  5️⃣  - 更改模型 (Change Model)
  6️⃣  - 查看帮助 (Show Help)
  0️⃣  - 退出 (Exit)
────────────────────────────
请选择 (0-6): 1
```

#### 步骤 5：输入图像路径

```
请输入图像文件路径 (或输入 'list' 查看目录): photo.jpg

💡 如果不确定文件名，输入 'list' 可以看到当前目录的所有文件
```

#### 步骤 6：设置置信度（可选）

```
请输入置信度 (0-1, 默认 0.5): 0.5

💡 推荐值：0.5
   - 0.3 = 敏感的，会检测多但可能误检
   - 0.5 = 平衡，推荐
   - 0.8 = 严格的，只检测很确定的物体
```

#### 步骤 7：查看结果

```
✓ 检测到 5 个物体
  1. person: 95.23%
  2. person: 87.45%
  ...

✓ 结果已保存到: result_photo.jpg
```

#### 步骤 8：打开结果图像

```
使用任何看图工具打开：result_photo.jpg

你会看到：
  - 原始图像
  - 标注框（矩形）显示检测到的物体
  - 物体名称和置信度标签
```

---

## 任务 2️⃣ ：调整置信度参数对比

### 目的

理解置信度如何影响检测结果：
- **低置信度** → 检测多但可能有误
- **高置信度** → 检测少但准确

### 方式 1：使用菜单（最简单）

```bash
python interactive_detect.py
```

选择选项 `4` - 置信度对比：

```
请选择 (0-6): 4
请输入图像文件路径: photo.jpg
```

**自动对比 conf = 0.3, 0.5, 0.7, 0.9 的结果**

#### 对比输出示例

```
📊 置信度对比实验
   图像: photo.jpg
────────────────────────────

【conf = 0.3】
  检测到 8 个物体
    - person: 3
    - car: 2
    - dog: 1
    - chair: 2

【conf = 0.5】
  检测到 5 个物体
    - person: 2
    - car: 1
    - dog: 1
    - chair: 1

【conf = 0.7】
  检测到 2 个物体
    - person: 1
    - car: 1

【conf = 0.9】
  检测到 1 个物体
    - person: 1
```

#### 分析结果

| conf | 结果 | 特点 |
|------|------|------|
| 0.3 | 8个物体 | 最宽松，容易误检 |
| 0.5 | 5个物体 | ⭐ 平衡，推荐 |
| 0.7 | 2个物体 | 严格，准确率高 |
| 0.9 | 1个物体 | 最严格，可能漏检 |

### 方式 2：编写自己的脚本

创建 `compare.py`：

```python
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
image_path = 'photo.jpg'

print("置信度对比实验\n")

for conf in [0.3, 0.5, 0.7, 0.9]:
    print(f"conf = {conf}")
    results = model(image_path, conf=conf, verbose=False)
    
    for result in results:
        count = len(result.boxes)
        print(f"  → 检测到 {count} 个物体")
        
        if count > 0:
            classes = {}
            for box in result.boxes:
                class_name = result.names[int(box.cls[0])]
                classes[class_name] = classes.get(class_name, 0) + 1
            
            for class_name, num in classes.items():
                print(f"     • {class_name}: {num}")
    print()
```

运行：

```bash
python compare.py
```

### 应用场景

| 场景 | 推荐 conf | 原因 |
|------|----------|------|
| 自动驾驶 | 0.5 | 安全第一，检测多没关系 |
| 人数统计 | 0.7 | 减少看不清的人被计数 |
| 物品检测 | 0.6 | 平衡准确性和完整性 |
| 严格质检 | 0.8-0.9 | 只接受完全匹配 |

---

## 任务 3️⃣ ：视频和摄像头检测

### 3a. 视频检测

#### 方式 1：使用菜单（推荐）

```bash
python interactive_detect.py
```

选择选项 `2` - 视频检测：

```
请选择 (0-6): 2
请输入视频文件路径: video.mp4
请输入置信度 (0-1, 默认 0.5): 0.5
```

**输出示例：**

```
🎬 正在检测视频: video.mp4
   置信度: 0.5
────────────────────────────
   总帧数: 3000
   帧率: 30 fps
   预计处理时间: ~100 秒

⏳ 正在处理... 这可能需要几分钟
  已处理 100 帧...
  已处理 200 帧...
  ...

✓ 视频处理完成!
   结果保存在: runs/detect/predict/
```

#### 方式 2：快速脚本

创建 `detect_video.py`：

```python
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
model('video.mp4', conf=0.5)
```

运行：

```bash
python detect_video.py
```

#### 查看结果

```
检测后的视频保存在：
F:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\runs\detect\predict\

打开 video.mp4 查看带标注的结果
```

---

### 3b. 摄像头实时检测

#### 方式 1：使用菜单（最简单）

```bash
python interactive_detect.py
```

选择选项 `3` - 摄像头实时检测：

```
请选择 (0-6): 3
请输入置信度 (0-1, 默认 0.5): 0.5
```

**画面会打开实时检测窗口：**

```
摄像头实时检测
────────────────────────────
   已处理 30 帧...
   已处理 60 帧...
   ...

✓ 摄像头已关闭，总共处理 150 帧
```

#### 操作按键

| 按键 | 功能 | 例子 |
|------|------|------|
| **q** | 退出检测 | 按一次 q 退出程序 |
| **s** | 保存当前帧 | 检测到好的结果，按 s 保存 |
| **p** | 暂停/继续 | 按 p 暂停，再按 p 继续 |

#### 保存的帧文件

```
当你按 s 时，文件会被保存：

webcam_frame_100.jpg
webcam_frame_200.jpg
webcam_frame_300.jpg
...
```

#### 方式 2：自己编写脚本

创建 `webcam.py`：

```python
import cv2
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)  # 0 = 默认摄像头

frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # 检测
    results = model(frame, conf=0.5, verbose=False)
    
    # 绘制结果
    annotated_frame = results[0].plot()
    
    # 显示
    cv2.imshow('YOLOv8 实时检测', annotated_frame)
    
    frame_count += 1
    if frame_count % 30 == 0:
        print(f"已处理 {frame_count} 帧")
    
    # 按 q 退出
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

运行：

```bash
python webcam.py
```

---

## 📊 完整对比表

| 任务 | 脚本 | 用时 | 难度 | 输出 |
|-----|------|------|------|------|
| 检测图像 | `interactive_detect.py` | 5秒 | ⭐ | result_*.jpg |
| 对比置信度 | `interactive_detect.py` | 20秒 | ⭐ | compare_conf_*.jpg |
| 检测视频 | 菜单或脚本 | 1-5分钟 | ⭐⭐ | runs/detect/predict/ |
| 摄像头检测 | `interactive_detect.py` | 实时 | ⭐⭐ | webcam_frame_*.jpg |

---

## 🎯 学习路径建议

### 上午（30分钟）

1. ✅ 运行 `python demo.py` 看演示
2. ✅ 运行 `python detect.py` 看基本效果
3. ✅ 用 `interactive_detect.py` 检测 sample.jpg

### 下午（1小时）

4. ✅ 准备自己的照片
5. ✅ 使用菜单检测你的照片（选项1）
6. ✅ 对比不同置信度（选项4）

### 晚上（1小时）

7. ✅ 准备一个视频（或手机录制30秒视频）
8. ✅ 检测视频（选项2）
9. ✅ 尝试摄像头实时检测（选项3）

---

## 💡 进阶技巧

### 批量检测多个图像

```python
from pathlib import Path
from ultralytics import YOLO

model = YOLO('yolov8n.pt')

# 检测 photos 文件夹中的所有 jpg
for img_file in Path('photos').glob('*.jpg'):
    print(f"检测: {img_file}")
    results = model(str(img_file), conf=0.5)
    # results[0].save(filename=f"result_{img_file.stem}.jpg")
```

### 批量检测视频

```python
video_files = ['video1.mp4', 'video2.mp4', 'video3.mp4']

for video in video_files:
    print(f"处理: {video}")
    model(video, conf=0.5)
    print(f"完成: {video}\n")
```

### 提取检测数据为CSV

```python
import csv

results = model('photo.jpg', conf=0.5)

with open('detections.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow(['类别', '置信度', 'x1', 'y1', 'x2', 'y2'])
    
    for result in results:
        for box in result.boxes:
            class_name = result.names[int(box.cls[0])]
            conf = float(box.conf[0])
            x1, y1, x2, y2 = box.xyxy[0]
            
            writer.writerow([class_name, f'{conf:.2f}', 
                           f'{int(x1)}', f'{int(y1)}', 
                           f'{int(x2)}', f'{int(y2)}'])
```

---

## 🆘 常见问题

### Q: 我的照片在哪个文件夹？
**A:** 同样的文件夹，直接看项目目录：
```
F:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\
```

### Q: 怎么知道有哪些图像文件？
**A:** 在 `interactive_detect.py` 中输入 `list`，会显示所有文件。

### Q: 处理速度太慢怎么办？
**A:** 三个办法：
1. 使用 nano 模型（已在用）
2. 降低 imgsz 参数（如 416 而不是 640）
3. 只在 GPU 可用时检测视频

### Q: 检测到的东西不对怎么办？
**A:** 调整置信度：
- 太多误检 → 提高 conf (0.5 → 0.8)
- 太多漏检 → 降低 conf (0.5 → 0.3)

### Q: 可以检测什么物体？
**A:** YOLOv8 预训练模型支持 80 种物体：
```
人、车、自行车、狗、猫、马、羊、牛、椅子、
沙发、桌子、瓶子、杯子、手机、电脑、...
```

---

## 📝 总结

现在你已经掌握了 YOLOv8 的三大核心任务：

1. **✅ 检测真实图像** - 用你自己的照片尝试
2. **✅ 调整参数** - 理解置信度如何影响结果
3. **✅ 视频/摄像头** - 实时或批量处理

**下一步？** 根据你的兴趣：
- 自己训练模型检测特定物体
- 集成到 Web 应用
- 用于安防监控
- 图片/视频分析

祝你探索愉快！🚀
