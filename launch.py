#!/usr/bin/env python3
"""
YOLOv8 交互式对象检测系统 - 一键启动脚本
提供友好的菜单界面，快速开始各种检测任务
"""

import os
import sys
import time
from pathlib import Path

# 自动安装依赖
try:
    from ultralytics import YOLO
except ImportError:
    print("正在安装依赖...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "ultralytics", "-q"], check=True)

from interactive_detect import YOLODetector


class LaunchUI:
    """启动菜单UI类"""
    
    def __init__(self):
        self.detector = None
        self.model_size = "yolov8m.pt"  # 默认使用中等模型
    
    def clear_screen(self):
        """清屏"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """打印项目头部信息"""
        print("=" * 70)
        print("🚀 YOLOv8 交互式对象检测系统".center(70))
        print("=" * 70)
        print()
    
    def print_menu(self):
        """打印主菜单"""
        self.print_header()
        print("📋 请选择功能（输入数字选择）：")
        print()
        print("  1️⃣  - 图像检测 (Image Detection)")
        print("       上传图像后输出检测结果（彩色框+类名+置信度）")
        print()
        print("  2️⃣  - 实时摄像头检测 (Webcam Detection)")
        print("       使用摄像头进行实时目标检测")
        print()
        print("  3️⃣  - 视频检测 (Video Detection)")
        print("       处理本地视频文件并输出检测结果")
        print()
        print("  4️⃣  - 置信度对比 (Confidence Comparison)")
        print("       比较不同置信度阈值的检测效果")
        print()
        print("  5️⃣  - 模型选择 (Model Selection)")
        print("       切换不同大小的YOLOv8模型")
        print()
        print("  6️⃣  - 关于项目 (About)")
        print("       查看项目信息")
        print()
        print("  0️⃣  - 退出 (Exit)")
        print()
    
    def print_separator(self):
        """打印分隔线"""
        print("-" * 70)
    
    def get_choice(self, prompt="请输入选择 (0-6): "):
        """获取用户选择"""
        while True:
            try:
                choice = input(prompt).strip()
                if choice in ['0', '1', '2', '3', '4', '5', '6']:
                    return choice
                print("❌ 输入无效，请输入 0-6 的数字")
            except KeyboardInterrupt:
                print("\n已取消操作")
                return "0"
    
    def print_about(self):
        """打印项目信息"""
        self.clear_screen()
        self.print_header()
        print("📊 项目信息")
        print()
        print("项目名称：YOLOv8 交互式对象检测系统")
        print("技术栈：Python 3.14+, YOLOv8, OpenCV, PyTorch")
        print()
        print("✨ 主要功能：")
        print("  • 实时目标检测（图像、视频、摄像头）")
        print("  • 自定义可视化（彩色边框、类名、置信度）")
        print("  • 置信度参数调整（0.3/0.5/0.7/0.9）")
        print("  • 多个模型尺寸选择（nano → xlarge）")
        print()
        print("📁 输出位置：pictures_package/image_detection_results/")
        print()
        print("🔗 GitHub: https://github.com/QiJunCai333/yolo-v8-demo")
        print()
        self.print_separator()
        input("按 Enter 返回菜单...")
    
    def select_model(self):
        """模型选择菜单"""
        self.clear_screen()
        self.print_header()
        print("🎯 选择YOLOv8模型")
        print()
        models = {
            "1": ("yolov8n.pt", "Nano (最小，最快)      - 3M参数"),
            "2": ("yolov8s.pt", "Small (小)           - 11M参数"),
            "3": ("yolov8m.pt", "Medium (中，推荐)     - 25M参数 ⭐"),
            "4": ("yolov8l.pt", "Large (大)           - 53M参数"),
            "5": ("yolov8x.pt", "X-Large (超大，最准)   - 71M参数"),
        }
        
        for key, (model, desc) in models.items():
            mark = " ← 当前" if model == self.model_size else ""
            print(f"  {key}. {desc}{mark}")
        print()
        print("  0. 返回")
        print()
        
        choice = self.get_choice("请选择模型 (0-5): ")
        
        if choice == "0":
            return
        
        if choice in models:
            self.model_size = models[choice][0]
            print(f"✓ 已选择 {models[choice][1]}")
            time.sleep(1)
        
        # 初始化模型
        self.load_model()
    
    def load_model(self):
        """加载模型"""
        print(f"\n正在加载模型 {self.model_size}...")
        print("(首次加载可能需要几秒钟)")
        print()
        self.detector = YOLODetector(self.model_size)
    
    def image_detection(self):
        """图像检测功能"""
        if self.detector is None:
            self.load_model()
        
        self.clear_screen()
        self.print_header()
        print("📸 图像检测模式")
        self.print_separator()
        print()
        print("请输入图像文件路径：")
        print("  例如: pictures_package/3c0c1882e1381c1677298a507489e9f8.jpg")
        print()
        
        image_path = input("图像路径: ").strip()
        
        if not image_path:
            print("❌ 路径不能为空")
            time.sleep(1)
            return
        
        if not Path(image_path).exists():
            print(f"❌ 找不到文件: {image_path}")
            time.sleep(1)
            return
        
        # 获取置信度
        print()
        conf = self.get_confidence()
        
        print()
        self.print_separator()
        
        # 执行检测
        self.detector.detect_image(image_path, conf=conf)
        
        print()
        input("按 Enter 返回菜单...")
    
    def webcam_detection(self):
        """摄像头检测功能"""
        if self.detector is None:
            self.load_model()
        
        self.clear_screen()
        self.print_header()
        print("📹 摄像头实时检测模式")
        self.print_separator()
        print()
        
        conf = self.get_confidence()
        
        print()
        print("按说明操作：")
        print("  • 按 'q' 退出摄像头")
        print("  • 按 's' 保存当前帧")
        print()
        self.print_separator()
        print()
        
        self.detector.detect_webcam(conf=conf)
        
        print()
        input("按 Enter 返回菜单...")
    
    def video_detection(self):
        """视频检测功能"""
        if self.detector is None:
            self.load_model()
        
        self.clear_screen()
        self.print_header()
        print("🎬 视频检测模式")
        self.print_separator()
        print()
        print("请输入视频文件路径：")
        print()
        
        video_path = input("视频路径: ").strip()
        
        if not video_path:
            print("❌ 路径不能为空")
            time.sleep(1)
            return
        
        if not Path(video_path).exists():
            print(f"❌ 找不到文件: {video_path}")
            time.sleep(1)
            return
        
        # 获取置信度
        print()
        conf = self.get_confidence()
        
        print()
        self.print_separator()
        
        # 执行检测
        self.detector.detect_video(video_path, conf=conf)
        
        print()
        input("按 Enter 返回菜单...")
    
    def confidence_comparison(self):
        """置信度对比功能"""
        if self.detector is None:
            self.load_model()
        
        self.clear_screen()
        self.print_header()
        print("📊 置信度对比分析")
        self.print_separator()
        print()
        print("请输入图像文件路径：")
        print()
        
        image_path = input("图像路径: ").strip()
        
        if not image_path:
            print("❌ 路径不能为空")
            time.sleep(1)
            return
        
        if not Path(image_path).exists():
            print(f"❌ 找不到文件: {image_path}")
            time.sleep(1)
            return
        
        print()
        print("将使用预设置信度进行对比：0.3, 0.5, 0.7, 0.9")
        self.print_separator()
        print()
        
        # 执行对比
        self.detector.compare_confidence(image_path)
        
        print()
        input("按 Enter 返回菜单...")
    
    def get_confidence(self):
        """获取置信度参数"""
        print("选择置信度阈值：")
        print("  1. 0.3 (宽松，检测更多，容易误报)")
        print("  2. 0.5 (标准，推荐使用) ⭐")
        print("  3. 0.7 (严格，检测精准)")
        print("  4. 0.9 (非常严格，只检测高置信度)")
        print("  5. 自定义")
        print()
        
        choice = self.get_choice("请选择 (1-5): ")
        
        conf_map = {"1": 0.3, "2": 0.5, "3": 0.7, "4": 0.9}
        
        if choice in conf_map:
            return conf_map[choice]
        elif choice == "5":
            while True:
                try:
                    custom_conf = float(input("请输入置信度 (0.0-1.0): "))
                    if 0.0 <= custom_conf <= 1.0:
                        return custom_conf
                    print("❌ 置信度必须在 0.0 到 1.0 之间")
                except ValueError:
                    print("❌ 请输入有效的数字")
        
        return 0.5  # 默认值
    
    def run(self):
        """主循环"""
        try:
            self.clear_screen()
            print("🔄 初始化系统...")
            print()
            self.load_model()
            
            while True:
                self.clear_screen()
                self.print_menu()
                
                choice = self.get_choice()
                
                if choice == "0":
                    self.clear_screen()
                    print("👋 感谢使用 YOLOv8 对象检测系统！")
                    print()
                    break
                elif choice == "1":
                    self.image_detection()
                elif choice == "2":
                    self.webcam_detection()
                elif choice == "3":
                    self.video_detection()
                elif choice == "4":
                    self.confidence_comparison()
                elif choice == "5":
                    self.select_model()
                elif choice == "6":
                    self.print_about()
        
        except KeyboardInterrupt:
            print("\n\n👋 已中断程序")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")
            import traceback
            traceback.print_exc()
            input("\n按 Enter 退出...")
            sys.exit(1)


def main():
    """主入口"""
    launcher = LaunchUI()
    launcher.run()


if __name__ == "__main__":
    main()
