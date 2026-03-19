# 🎯 YOLOv8 快速参考卡

## ⚡ 最快开始（30秒）

```bash
python interactive_detect.py
```

然后按菜单选择：
- **1** = 检测图像
- **2** = 检测视频  
- **3** = 摄像头实时
- **4** = 参数对比
- **0** = 退出

---

## 📋 三大任务速查

### 任务 1️⃣：检测你的照片

```bash
python interactive_detect.py
选择: 1
输入: photo.jpg
置信度: 0.5 (回车使用默认)
```

**查看结果：** `result_photo.jpg`

**详细步骤：** [THREE_TASKS_GUIDE.md - 任务1](THREE_TASKS_GUIDE.md#任务1-检测真实图像)

---

### 任务 2️⃣：对比置信度参数

```bash
python interactive_detect.py
选择: 4
输入: photo.jpg
```

**自动对比：** conf = 0.3, 0.5, 0.7, 0.9

**查看结果：** `compare_conf_*.jpg`

**详细步骤：** [THREE_TASKS_GUIDE.md - 任务2](THREE_TASKS_GUIDE.md#任务2-调整置信度参数对比)

**参数建议：**
| 值 | 特点 | 适用 |
|----|------|------|
| 0.3-0.5 | 敏感 | 普通检测 |
| 0.5 | ⭐ 推荐 | 平衡 |
| 0.7-0.9 | 严格 | 高精度需求 |

---

### 任务 3️⃣：视频和摄像头

**视频检测：**
```bash
python interactive_detect.py
选择: 2
输入: video.mp4
```

**摄像头检测：**
```bash
python interactive_detect.py
选择: 3
```

**快捷键：**
- **q** = 退出
- **s** = 保存帧
- **p** = 暂停/继续

**详细步骤：** [THREE_TASKS_GUIDE.md - 任务3](THREE_TASKS_GUIDE.md#任务3-视频和摄像头检测)

---

## 📚 文档导航

| 需求 | 文档 | 时间 |
|------|------|------|
| 快速开始 | [QUICK_START.md](QUICK_START.md) | 10分钟 |
| 详细步骤 | [THREE_TASKS_GUIDE.md](THREE_TASKS_GUIDE.md) | 20分钟 ⭐ |
| 完整参考 | [USAGE_GUIDE.md](USAGE_GUIDE.md) | 30分钟 |
| 项目索引 | [INDEX.md](INDEX.md) | 5分钟 |
| 自动演示 | `python demo.py` | 10分钟 |

---

## 💻 代码示例

### 简单检测

```python
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
results = model('photo.jpg', conf=0.5)

for result in results:
    print(f"检测到: {len(result.boxes)} 个物体")
```

### 视频检测

```python
model = YOLO('yolov8n.pt')
model('video.mp4', conf=0.5)
```

### 摄像头检测

```python
import cv2
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    results = model(frame, conf=0.5, verbose=False)
    annotated = results[0].plot()
    cv2.imshow('YOLOv8', annotated)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

更多示例：[QUICK_START.md](QUICK_START.md#示例2-调整参数)

---

## 🔧 参数速记

```python
results = model(
    image,
    conf=0.5,      # 置信度，越低检测越多
    imgsz=640,     # 输入大小，越大越精细
    iou=0.45,      # 去重阈值
    max_det=300,   # 最多检测数
)
```

**常用组合：**
```python
# 高精度
model(image, conf=0.7, imgsz=1280)

# 平衡 ⭐
model(image, conf=0.5, imgsz=640)

# 高速
model(image, conf=0.3, imgsz=416)
```

---

## 🎛️ 模型选择

```python
YOLO('yolov8n.pt')   # 最快，3.2MB
YOLO('yolov8s.pt')   # 快，27MB
YOLO('yolov8m.pt')   # 平衡 ⭐，91MB
YOLO('yolov8l.pt')   # 准，258MB
YOLO('yolov8x.pt')   # 最准，668MB
```

在菜单选项 5 切换模型

---

## ❓ 常见问题

### Q: 检测速度慢？
**A:** 
1. 用 nano 模型（已在用）
2. 降低 imgsz 参数 (640→416)
3. 提高 conf 参数（越高越快）

### Q: 误检过多？
**A:** 提高 conf 值 (0.5→0.8)

### Q: 漏检较多？
**A:** 降低 conf 值 (0.5→0.3) 或增加 imgsz

### Q: 摄像头打不开？
**A:** 
1. 检查系统设置允许权限
2. 尝试摄像头号 0, 1, 2
3. 其他应用是否占用

更多问题：[USAGE_GUIDE.md - 故障排除](USAGE_GUIDE.md#-故障排除)

---

## 📂 项目文件清单

```
yolo-v8-demo/
├── 🐍 脚本 (用这些)
│   ├── interactive_detect.py ⭐ 推荐
│   ├── detect.py
│   └── demo.py
│
├── 📖 文档 (读这些)
│   ├── QUICK_START.md
│   ├── THREE_TASKS_GUIDE.md ⭐ 强烈推荐
│   ├── USAGE_GUIDE.md
│   ├── INDEX.md
│   └── README.md
│
├── 📷 示例文件
│   ├── sample.jpg
│   ├── result_sample.jpg
│   └── demo_result_basic.jpg
│
└── 📦 配置
    ├── requirements.txt
    ├── yolov8n.pt (模型文件)
    └── results/ (输出目录)
```

---

## 🚦 一分钟快速检查

- ✅ 已安装 Python？ → `python --version`
- ✅ 已进入项目目录？ → `cd yolo-v8-demo`
- ✅ 已放入照片？ → 复制 JPG/PNG 到此目录
- ✅ 准备好了？ → `python interactive_detect.py`

---

## 🎓 学习进度

```
第1步 (5分钟)
  └─ 运行 python detect.py
    └─ ✅ 看到基本效果

第2步 (15分钟)
  └─ 运行 python interactive_detect.py
    └─ 选项 1 检测 sample.jpg
    └─ ✅ 会使用菜单

第3步 (20分钟)
  └─ 准备自己的照片
    └─ 按 THREE_TASKS_GUIDE.md - 任务1 操作
    └─ ✅ 能检测真实图像

第4步 (30分钟)
  └─ 按 THREE_TASKS_GUIDE.md - 任务2 操作
    └─ ✅ 理解置信度参数

第5步 (45分钟)
  └─ 按 THREE_TASKS_GUIDE.md - 任务3 操作
    └─ ✅ 能处理视频和摄像头

总计：约 2 小时就能掌握全部主要功能！
```

---

## 📞 需要帮助？

1. **查看自动帮助**
   ```bash
   python interactive_detect.py
   选择: 6
   ```

2. **阅读详细文档**
   - [THREE_TASKS_GUIDE.md](THREE_TASKS_GUIDE.md)（推荐）
   - [USAGE_GUIDE.md](USAGE_GUIDE.md)

3. **官方资源**
   - 文档：https://docs.ultralytics.com
   - GitHub：https://github.com/ultralytics/ultralytics

---

## 🎉 你现在已经拥有

✅ 完整的YOLOv8检测系统
✅ 交互式菜单工具（无需编码）
✅ 自动演示脚本
✅ 详细的教程和文档
✅ 代码示例和最佳实践

**现在就开始吧！** 🚀

```bash
python interactive_detect.py
```

---

*最后更新：2026年3月18日*
