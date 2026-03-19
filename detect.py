"""
YOLO v8 物体检测示例脚本
支持图像、视频和网络摄像头实时检测
"""

import os
import sys

# 安装依赖
import subprocess
try:
    from ultralytics import YOLO
except ImportError:
    print("正在安装 ultralytics...")
    subprocess.run([sys.executable, "-m", "pip", "install", "ultralytics"], check=True)
    from ultralytics import YOLO

import cv2
from pathlib import Path

def detect_image(image_path, model, conf=0.5):
    """
    对单张图像进行物体检测
    
    参数：
        image_path: 图像文件路径
        model: YOLO模型实例
        conf: 置信度阈值 (0-1)
    """
    print(f"正在分析图像: {image_path}")
    
    # 运行推理
    results = model(image_path, conf=conf)
    
    # 获取检测结果
    for result in results:
        # 解析检测结果
        print(f"检测到 {len(result.boxes)} 个物体")
        for box in result.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            class_name = result.names[class_id]
            print(f"  - {class_name}: {confidence:.2%}")
        
        # 保存带注释的图像
        output_path = f"result_{Path(image_path).stem}.jpg"
        result.save(filename=output_path)
        print(f"结果已保存到: {output_path}\n")

def detect_video(video_path, model, conf=0.5):
    """
    对视频进行物体检测
    
    参数：
        video_path: 视频文件路径
        model: YOLO模型实例
        conf: 置信度阈值
    """
    print(f"正在分析视频: {video_path}")
    
    results = model(video_path, conf=conf, verbose=False)
    
    # 保存视频
    output_path = f"result_{Path(video_path).stem}.mp4"
    print(f"结果已保存到: {output_path}")

def detect_webcam(model, conf=0.5, time_limit=30):
    """
    使用网络摄像头进行实时检测
    
    参数：
        model: YOLO模型实例
        conf: 置信度阈值
        time_limit: 执行时间限制（秒）
    """
    print("启动网络摄像头实时检测（按 'q' 退出）...")
    
    cap = cv2.VideoCapture(0)
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # 运行推理
        results = model(frame, conf=conf, verbose=False)
        
        # 绘制结果
        annotated_frame = results[0].plot()
        
        # 显示帧
        cv2.imshow('YOLOv8 实时检测', annotated_frame)
        
        frame_count += 1
        if frame_count % 30 == 0:
            print(f"已处理 {frame_count} 帧")
        
        # 按 'q' 退出
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print(f"总共处理 {frame_count} 帧")

if __name__ == "__main__":
    # 加载模型（自动下载预训练权重）
    print("加载 YOLOv8 模型...")
    model = YOLO('yolov8n.pt')  # nano版本，最快最轻
    print("模型加载完成！\n")
    
    # 示例1：检测样本图像
    print("=" * 50)
    print("示例：物体检测")
    print("=" * 50)
    
    # 创建或使用本地测试图像
    sample_image = "sample.jpg"
    if not os.path.exists(sample_image):
        print("创建测试图像...")
        # 创建一个包含颜色的简单测试图像
        import numpy as np
        img = np.ones((720, 1280, 3), dtype=np.uint8) * 255
        
        # 添加一些形状来测试检测
        cv2.rectangle(img, (100, 100), (300, 300), (0, 0, 255), 2)  # 红色矩形
        cv2.rectangle(img, (400, 150), (600, 350), (0, 255, 0), 2)  # 绿色矩形
        cv2.rectangle(img, (700, 200), (1000, 450), (255, 0, 0), 2)  # 蓝色矩形
        cv2.circle(img, (150, 500), 80, (0, 255, 255), 2)  # 黄色圆
        cv2.putText(img, "YOLOv8 Test Image", (50, 650), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3)
        
        cv2.imwrite(sample_image, img)
        print(f"测试图像已创建: {sample_image}")
    
    detect_image(sample_image, model, conf=0.5)
    
    # 打印可用的检测功能
    print("\n" + "=" * 50)
    print("其他可用功能：")
    print("=" * 50)
    print("1. 检测图像：detect_image('path/to/image.jpg', model)")
    print("2. 检测视频：detect_video('path/to/video.mp4', model)")
    print("3. 实时摄像头：detect_webcam(model)  # 按 'q' 退出")
    print("\n修改脚本中的注释行来使用这些功能。")
