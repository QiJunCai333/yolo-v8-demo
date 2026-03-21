"""
YOLOv8 交互式检测工具
提供菜单式界面，轻松尝试图像、视频和摄像头检测
"""

import os
import sys
from pathlib import Path

# 自动安装依赖
try:
    from ultralytics import YOLO
except ImportError:
    print("正在安装 ultralytics...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "ultralytics", "-q"], check=True)
    from ultralytics import YOLO

import cv2
import numpy as np

# 导入本地质量优化模块
try:
    from config import Config, ModelSize
    from logger import get_logger
    from errors import ModelLoadError, WebcamError, InvalidConfidenceError, FileIOError
    logger = get_logger(__name__)
except ImportError:
    logger = None



class YOLODetector:
    """YOLOv8 检测器类"""
    
    def __init__(self, model_name='yolov8n.pt'):
        """初始化模型"""
        print(f"[\u6b63\u5728\u52a0\u8f7d\u6a21\u578b: {model_name}...]")
        self.model = YOLO(model_name)
        print("[\u6a21\u578b\u52a0\u8f7d\u6b22\u8fce!]\n")
        # 颜色缓存：为每个类别分配唯一颜色
        self.color_map = {}
    
    def _get_class_color(self, class_name: str) -> tuple:
        """为每个类别生成唯一的颜色 (BGR格式)
        
        Args:
            class_name: 类别名称
            
        Returns:
            BGR颜色元组 (B, G, R)
        """
        if class_name not in self.color_map:
            # 使用类名哈希值生成颜色
            hash_val = hash(class_name) & 0xFFFFFF
            b = (hash_val & 0xFF)
            g = ((hash_val >> 8) & 0xFF)
            r = ((hash_val >> 16) & 0xFF)
            # 确保颜色不太深
            self.color_map[class_name] = (max(b, 100), max(g, 100), max(r, 100))
        return self.color_map[class_name]
    
    def _visualize_detections(self, image: np.ndarray, result) -> np.ndarray:
        """自定义绘制检测结果
        
        Args:
            image: 输入图像 (BGR格式)
            result: YOLO检测结果
            
        Returns:
            绘制了检测框的图像
        """
        frame = image.copy()
        
        # 框的参数
        box_thickness = 2
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.6
        font_thickness = 2
        
        # 遍历所有检测框
        for box in result.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            class_name = result.names[class_id]
            
            # 获取边界框坐标
            coords = box.xyxy[0].cpu().numpy().astype(int)
            x1, y1, x2, y2 = coords[0], coords[1], coords[2], coords[3]
            
            # 获取该类别的颜色
            color = self._get_class_color(class_name)
            
            # 绘制边界框
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, box_thickness)
            
            # 准备标签文本（类名 + 置信度）
            label = f"{class_name} {confidence:.2%}"
            
            # 获取文本大小，用于绘制背景
            text_size = cv2.getTextSize(label, font, font_scale, font_thickness)[0]
            text_width, text_height = text_size[0], text_size[1]
            
            # 计算标签位置（在框的上方）
            label_y = max(y1 - 8, text_height + 4)
            label_x = x1
            
            # 绘制标签背景（半透明矩形）
            overlay = frame.copy()
            cv2.rectangle(
                overlay, 
                (label_x, label_y - text_height - 4),
                (label_x + text_width + 4, label_y + 4),
                color,
                -1
            )
            # 混合透明度
            cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
            
            # 绘制标签文字（白色，便于阅读）
            cv2.putText(
                frame,
                label,
                (label_x + 2, label_y - 4),
                font,
                font_scale,
                (255, 255, 255),  # 白色
                font_thickness
            )
        
        return frame

    def detect_image(self, image_path, conf=0.5, output_dir=None):
        """检测图像
        
        Args:
            image_path: 输入图像路径
            conf: 置信度阈值 (0.0-1.0)
            output_dir: 输出文件夹路径，默认为 pictures_package/image_detection_results
        """
        if not Path(image_path).exists():
            print(f"❌ 错误: 找不到图像文件: {image_path}")
            return
        
        # 设置输出目录
        if output_dir is None:
            output_dir = "pictures_package/image_detection_results"
        
        output_path_obj = Path(output_dir)
        output_path_obj.mkdir(parents=True, exist_ok=True)
        
        print(f"\n📸 正在检测图像: {image_path}")
        print(f"   置信度: {conf}")
        print("-" * 60)
        
        # 运行推理
        results = self.model(image_path, conf=conf, verbose=False)
        
        # 解析检测结果
        for result in results:
            detected_count = len(result.boxes)
            print(f"✓ 检测到 {detected_count} 个物体\n")
            
            if detected_count > 0:
                print("检测结果:")
                for idx, box in enumerate(result.boxes, 1):
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    class_name = result.names[class_id]
                    coords = box.xyxy[0]
                    
                    print(f"  {idx}. {class_name}")
                    print(f"     置信度: {confidence:.2%}")
                    print(f"     位置: ({int(coords[0])}, {int(coords[1])}) - ({int(coords[2])}, {int(coords[3])})")
                    print()
            
            # 读取原始图像，用自定义方法绘制检测结果
            image = cv2.imread(image_path)
            if image is not None:
                annotated_image = self._visualize_detections(image, result)
                
                # 保存自定义注释结果
                output_file = output_path_obj / f"result_{Path(image_path).stem}_annotated.jpg"
                cv2.imwrite(str(output_file), annotated_image)
                print(f"✓ 自定义注释结果已保存到: {output_file}")
            
            # 同时保存YOLO的默认结果
            output_file_default = output_path_obj / f"result_{Path(image_path).stem}.jpg"
            result.save(filename=str(output_file_default))
            print(f"✓ YOLO默认结果已保存到: {output_file_default}\n")
    
    def detect_video(self, video_path, conf=0.5):
        """检测视频"""
        if not Path(video_path).exists():
            print(f"❌ 错误: 找不到视频文件: {video_path}")
            return
        
        print(f"\n🎬 正在检测视频: {video_path}")
        print(f"   置信度: {conf}")
        print("-" * 60)
        
        # 获取视频信息
        cap = cv2.VideoCapture(video_path)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        
        print(f"   总帧数: {total_frames}")
        print(f"   帧率: {fps} fps")
        print(f"   预计处理时间: ~{total_frames // fps} 秒\n")
        
        cap.release()
        
        # 运行推理
        print("⏳ 正在处理... 这可能需要几分钟")
        results = self.model(video_path, conf=conf, verbose=False)
        
        print(f"\n✓ 视频处理完成!")
        print(f"   结果保存在: runs/detect/predict/\n")
    
    def _draw_cannon_blast(self, frame, x, y, size=80):
        """绘制炮弹爆炸动画 💥
        
        Args:
            frame: 视频帧
            x, y: 爆炸中心位置
            size: 爆炸范围大小
        """
        # 爆炸圆圈 (红色)
        cv2.circle(frame, (x, y), size, (0, 0, 255), 3)
        
        # 爆炸光晕 (黄色)
        cv2.circle(frame, (x, y), size // 2, (0, 255, 255), 2)
        
        # 爆炸内核 (白色)
        cv2.circle(frame, (x, y), size // 4, (255, 255, 255), -1)
        
        # 放射线效果
        num_rays = 12
        for i in range(num_rays):
            angle = (360 / num_rays) * i
            rad = np.radians(angle)
            
            # 外端点
            x_end = int(x + size * np.cos(rad))
            y_end = int(y + size * np.sin(rad))
            
            # 绘制放射线
            cv2.line(frame, (x, y), (x_end, y_end), (0, 165, 255), 2)
        
        # 爆炸文字
        cv2.putText(
            frame,
            "BOOM!",
            (x - 35, y + 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.2,
            (0, 0, 255),
            3
        )
    
    def detect_webcam(self, conf=0.5, save_frames=False):
        """使用摄像头进行实时检测，检测到杯子时发射炮弹"""
        print(f"\n📹 启动摄像头实时检测")
        print(f"   置信度: {conf}")
        print("-" * 60)
        print("   [按下按键操作]")
        print("   - 'q' 退出")
        print("   - 's' 保存当前帧")
        print("   - 'p' 暂停/继续")
        print("   🎉 检测到杯子时会发射炮弹!")
        print()
        
        # 尝试打开摄像头并验证可读帧（Windows 下 MSMF 可能出现 opened 但无法读帧）
        cap = None
        selected_backend = "UNKNOWN"
        backend_candidates = [
            ("CAP_DSHOW", cv2.CAP_DSHOW),
            ("CAP_MSMF", cv2.CAP_MSMF),
            ("CAP_ANY", cv2.CAP_ANY),
        ]

        for backend_name, backend_flag in backend_candidates:
            for attempt in range(2):
                test_cap = cv2.VideoCapture(0, backend_flag)
                if not test_cap.isOpened():
                    print(f"⚠️  摄像头初始化失败: {backend_name} (尝试 {attempt + 1}/2)")
                    test_cap.release()
                    continue

                # 优化摄像头参数
                test_cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # 最小缓冲
                test_cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # 降低分辨率
                test_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                test_cap.set(cv2.CAP_PROP_FPS, 30)
                test_cap.set(cv2.CAP_PROP_AUTOFOCUS, 0)  # 禁用自动对焦（避免延迟）

                # 初始化时就验证一次读取，避免后续循环持续报错
                ret, frame = test_cap.read()
                if ret and frame is not None:
                    cap = test_cap
                    selected_backend = backend_name
                    print(f"✓ 摄像头已启动: {backend_name} (尝试 {attempt + 1})")
                    break

                print(f"⚠️  摄像头读帧失败: {backend_name} (尝试 {attempt + 1}/2)")
                test_cap.release()

            if cap is not None:
                break

        if cap is None or not cap.isOpened():
            print("❌ 无法打开摄像头！")
            print("   可能原因:")
            print("   1. 摄像头未连接或被占用")
            print("   2. 摄像头驱动不兼容 (可尝试关闭QQ/微信/浏览器后重试)")
            print("   3. Windows 隐私权限未允许 Python 访问摄像头")
            print("   4. USB连接问题")
            return

        print(f"✓ 使用摄像头后端: {selected_backend}")
        
        # 预热摄像头（丢弃前几帧）
        print("⏳ 正在预热摄像头...")
        for _ in range(5):
            ret, _ = cap.read()
            if not ret:
                print("⚠️  摄像头预热失败，继续尝试...")
        
        print("✓ 摄像头就绪\n")
        
        frame_count = 0
        paused = False
        last_frame = None
        failed_frame_count = 0
        
        print("🎬 实时检测进行中...\n")
        
        try:
            while True:
                ret, frame = cap.read()
                
                if not ret or frame is None:
                    failed_frame_count += 1
                    if failed_frame_count > 10:
                        print("❌ 连续读取失败，摄像头可能已断开")
                        break
                    print(f"⚠️  读取帧失败（{failed_frame_count}/10），重试...")
                    import time
                    time.sleep(0.1)
                    continue
                
                failed_frame_count = 0  # 成功读取，重置计数
                last_frame = frame.copy()
                
                if not paused:
                    # 运行推理
                    results = self.model(frame, conf=conf, verbose=False)
                    
                    if results and len(results) > 0:
                        annotated_frame = results[0].plot()
                        result = results[0]
                        
                        # 检测杯子并绘制炮弹动画
                        cup_detected = False
                        for box in result.boxes:
                            class_id = int(box.cls[0])
                            class_name = result.names[class_id]
                            
                            # 检测杯子 (支持多种类名)
                            if any(x in class_name.lower() for x in ['cup', 'bottle', 'glass']):
                                coords = box.xyxy[0]
                                x_center = int((coords[0] + coords[2]) / 2)
                                y_center = int((coords[1] + coords[3]) / 2)
                                
                                # 持续向杯子位置发射炮弹 💥
                                self._draw_cannon_blast(annotated_frame, x_center, y_center, size=100)
                                cup_detected = True
                        
                        if cup_detected:
                            print(f"   💥 BOOM! 持续轰击中... 💥")
                    else:
                        annotated_frame = frame
                    
                    frame_count += 1
                    
                    # 添加帧信息
                    cv2.putText(
                        annotated_frame,
                        f"Frame: {frame_count} | Conf: {conf}",
                        (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 0),
                        2
                    )
                    
                    if frame_count % 30 == 0:
                        print(f"   已处理 {frame_count} 帧...")
                else:
                    cv2.putText(
                        frame,
                        "PAUSED",
                        (frame.shape[1]//2 - 100, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1.5,
                        (0, 0, 255),
                        3
                    )
                    annotated_frame = frame
                
                cv2.imshow('YOLOv8 实时检测', annotated_frame)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s') and last_frame is not None:
                    filename = f"webcam_frame_{frame_count}.jpg"
                    cv2.imwrite(filename, annotated_frame)
                    print(f"✓ 帧已保存: {filename}")
                elif key == ord('p'):
                    paused = not paused
                    status = "暂停" if paused else "继续"
                    print(f"   [{status}]")
        
        except KeyboardInterrupt:
            print("\n中断检测...")
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print(f"\n✓ 摄像头已关闭，总共处理 {frame_count} 帧\n")
    
    def compare_confidence(self, image_path, conf_values=[0.3, 0.5, 0.7, 0.9]):
        """对比不同置信度的检测结果"""
        if not Path(image_path).exists():
            print(f"❌ 错误: 找不到图像文件: {image_path}")
            return
        
        print(f"\n📊 置信度对比实验")
        print(f"   图像: {image_path}")
        print("-" * 60)
        
        for conf in conf_values:
            print(f"\n【conf = {conf}】")
            results = self.model(image_path, conf=conf, verbose=False)
            
            for result in results:
                detected_count = len(result.boxes)
                print(f"  检测到 {detected_count} 个物体")
                
                if detected_count > 0:
                    detections = {}
                    for box in result.boxes:
                        class_id = int(box.cls[0])
                        class_name = result.names[class_id]
                        detections[class_name] = detections.get(class_name, 0) + 1
                    
                    for class_name, count in sorted(detections.items()):
                        print(f"    - {class_name}: {count}")
                
                # 保存对比结果
                output_path = f"compare_conf_{conf}_{Path(image_path).stem}.jpg"
                result.save(filename=output_path)
        
        print(f"\n✓ 对比完成！所有结果已保存。\n")


def print_menu():
    """打印菜单"""
    print("\n" + "=" * 60)
    print("🎯 YOLOv8 物体检测工具 - 主菜单")
    print("=" * 60)
    print("\n选择功能:")
    print("  1️⃣  - 检测图像 (Image Detection)")
    print("  2️⃣  - 检测视频 (Video Detection)")
    print("  3️⃣  - 摄像头实时检测 (Webcam Detection)")
    print("  4️⃣  - 置信度对比 (Confidence Comparison)")
    print("  5️⃣  - 更改模型 (Change Model)")
    print("  6️⃣  - 查看帮助 (Show Help)")
    print("  0️⃣  - 退出 (Exit)")
    print("\n" + "-" * 60)


def get_file_path(file_type="图像"):
    """获取文件路径"""
    while True:
        path = input(f"\n请输入{file_type}文件路径 (或输入 'list' 查看目录): ").strip()
        
        if path.lower() == 'list':
            files = list(Path(".").glob("*.*"))
            print(f"\n当前目录文件:")
            for f in files[:20]:  # 最多显示20个
                print(f"  - {f}")
            continue
        
        if path and Path(path).exists():
            return path
        else:
            print(f"❌ 文件不存在: {path}")


def get_confidence():
    """获取置信度参数"""
    while True:
        try:
            conf = float(input("\n请输入置信度 (0-1, 默认 0.5): ").strip() or "0.5")
            if 0 <= conf <= 1:
                return conf
            else:
                print("❌ 置信度必须在 0-1 之间")
        except ValueError:
            print("❌ 请输入有效的数字")


def show_help():
    """显示帮助信息"""
    print("\n" + "=" * 60)
    print("📖 YOLOv8 使用帮助")
    print("=" * 60)
    print("""
【1️⃣ 检测图像】
  - 输入图像文件路径
  - 选择置信度阈值 (0.5 推荐)
  - 结果保存为 result_*.jpg

【2️⃣ 检测视频】
  - 输入视频文件路径 (.mp4, .avi 等)
  - 处理整个视频文件
  - 结果保存在 runs/detect/predict/ 目录

【3️⃣ 摄像头实时检测】  
  - 需要连接摄像头（笔记本内置或USB)
  - 实时显示检测结果
  - 按 'q' 退出, 's' 保存当前帧, 'p' 暂停

【4️⃣ 置信度对比】
  - 同一图像用不同置信度检测
  - 帮助你找到最佳参数
  - 结果保存为 compare_conf_*.jpg

【5️⃣ 更改模型】
  - yolov8n.pt - Nano (最快,3.2MB)
  - yolov8s.pt - Small (27MB)
  - yolov8m.pt - Medium (91.4MB)  ⭐ 推荐
  - yolov8l.pt - Large (258MB)
  - yolov8x.pt - XLarge (668MB)

【置信度说明】
  - 0.1-0.3: 检测多,误检多
  - 0.5: 平衡,推荐使用 ⭐
  - 0.7-0.9: 检测少,准确率高
  - 0.95+: 只检测最确定的物体

【提示】
  - 使用 'list' 命令查看当前目录文件
  - 支持相对路径和绝对路径
  - 第一次运行需要下载模型文件 (~6MB)
    """)
    print("=" * 60)


def main():
    """主程序"""
    print("\n🚀 正在初始化 YOLOv8...")
    detector = YOLODetector('yolov8m.pt')  # Medium模型 - 精度更高
    
    while True:
        print_menu()
        choice = input("请选择 (0-6): ").strip()
        
        if choice == '0':
            print("\n👋 感谢使用 YOLOv8! 再见!")
            break
        
        elif choice == '1':
            # 检测图像
            image_path = get_file_path("图像")
            if image_path:
                conf = get_confidence()
                detector.detect_image(image_path, conf=conf)
        
        elif choice == '2':
            # 检测视频
            video_path = get_file_path("视频")
            if video_path:
                conf = get_confidence()
                detector.detect_video(video_path, conf=conf)
        
        elif choice == '3':
            # 摄像头检测
            conf = get_confidence()
            detector.detect_webcam(conf=conf)
        
        elif choice == '4':
            # 置信度对比
            image_path = get_file_path("图像")
            if image_path:
                detector.compare_confidence(image_path)
        
        elif choice == '5':
            # 更改模型
            print("\n可用模型:")
            models = {
                '1': 'yolov8n.pt',
                '2': 'yolov8s.pt',
                '3': 'yolov8m.pt',
                '4': 'yolov8l.pt',
                '5': 'yolov8x.pt'
            }
            for k, v in models.items():
                print(f"  {k} - {v}")
            
            model_choice = input("\n选择模型 (1-5): ").strip()
            if model_choice in models:
                print(f"\n正在加载模型: {models[model_choice]}...")
                detector = YOLODetector(models[model_choice])
            else:
                print("❌ 无效选择")
        
        elif choice == '6':
            # 帮助
            show_help()
        
        else:
            print("❌ 无效选择，请重试")
        
        input("\n按 Enter 继续...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n中断程序...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
