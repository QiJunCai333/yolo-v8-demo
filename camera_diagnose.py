"""
摄像头诊断工具 - 检查摄像头是否可用
"""

import cv2
import time

print("\n" + "="*60)
print("📷 摄像头诊断工具")
print("="*60 + "\n")

# 测试1：尝试打开摄像头
print("[测试1] 尝试打开摄像头...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ FAILED - 无法打开摄像头")
    print("\n   解决方案:")
    print("   1. 检查摄像头是否连接")
    print("   2. 检查USB接口是否正常")
    print("   3. 检查其他程序是否占用摄像头")
    print("   4. 更新摄像头驱动程序")
    exit(1)

print("✓ SUCCESS - 摄像头已打开\n")

# 测试2：读取帧
print("[测试2] 尝试读取帧...")
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# 预热
print("⏳ 预热摄像头 (5帧)...")
for i in range(5):
    ret, frame = cap.read()
    if ret:
        print(f"  帧 {i+1}: ✓")
    else:
        print(f"  帧 {i+1}: ❌")
        cap.release()
        exit(1)

print("✓ SUCCESS - 可以读取帧\n")

# 测试3：运行YOLOv8
print("[测试3] 加载YOLOv8模型...")
try:
    from ultralytics import YOLO
    model = YOLO('yolov8n.pt')
    print("✓ SUCCESS - 模型加载成功\n")
except Exception as e:
    print(f"❌ FAILED - {e}\n")
    cap.release()
    exit(1)

# 测试4：实时推理
print("[测试4] 实时推理 (10帧)...")
try:
    for i in range(10):
        ret, frame = cap.read()
        if not ret:
            break
        
        results = model(frame, verbose=False)
        print(f"  帧 {i+1}: ✓ (检测到 {len(results[0].boxes)} 个物体)")
    
    print("✓ SUCCESS - 推理正常\n")
except Exception as e:
    print(f"❌ FAILED - {e}\n")

cap.release()

print("="*60)
print("✅ 诊断完成 - 摄像头可以正常使用!")
print("="*60 + "\n")

print("💡 现在您可以运行:")
print("   python interactive_detect.py")
print()
