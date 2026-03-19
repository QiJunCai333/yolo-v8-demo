"""
YOLOv8 自动演示脚本
展示各种检测功能的使用方法
不需要用户交互，直接运行查看效果
"""

import os
from pathlib import Path
from ultralytics import YOLO
import cv2
import numpy as np


def print_section(title):
    """打印章节标题"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def demo_basic_detection():
    """演示1：基础图像检测"""
    print_section("演示1️⃣：基础图像检测")
    
    print("📝 说明：")
    print("  - 这是最基础的检测功能")
    print("  - 输入一张图像，YOLOv8检测出其中的物体")
    print("  - 置信度为0.5（推荐值）\n")
    
    # 加载模型
    print("Loading YOLOv8 model...")
    model = YOLO('yolov8n.pt')
    
    # 使用示例图像
    if Path('sample.jpg').exists():
        print("✓ 检测 sample.jpg...")
        results = model('sample.jpg', conf=0.5, verbose=False)
        
        for result in results:
            print(f"\n✓ 检测结果:")
            print(f"  发现物体个数: {len(result.boxes)}")
            if len(result.boxes) > 0:
                for i, box in enumerate(result.boxes[:3], 1):  # 显示前3个
                    class_name = result.names[int(box.cls[0])]
                    confidence = float(box.conf[0])
                    print(f"    {i}. {class_name}: {confidence:.2%}")
            result.save(filename="demo_result_basic.jpg")
            print(f"\n✓ 结果已保存到: demo_result_basic.jpg")
    else:
        print("⚠️  sample.jpg 不存在，跳过此演示")


def demo_confidence_comparison():
    """演示2：置信度对比"""
    print_section("演示2️⃣：置信度参数影响")
    
    print("📝 说明：")
    print("  - 置信度(conf)决定了检测的灵敏度")
    print("  - conf 低 = 检测多但可能误检")
    print("  - conf 高 = 检测少但准确率高\n")
    
    model = YOLO('yolov8n.pt')
    
    if Path('sample.jpg').exists():
        print("对同一图像用不同置信度检测：\n")
        
        conf_values = [0.3, 0.5, 0.8]
        for conf in conf_values:
            results = model('sample.jpg', conf=conf, verbose=False)
            for result in results:
                count = len(result.boxes)
                print(f"  conf={conf}  →  检测到 {count} 个物体")
                
                if count > 0:
                    # 统计类别
                    classes = {}
                    for box in result.boxes:
                        class_name = result.names[int(box.cls[0])]
                        classes[class_name] = classes.get(class_name, 0) + 1
                    for class_name, num in list(classes.items())[:3]:
                        print(f"            - {class_name}: {num}")
        
        print(f"\n💡 结论：置信度越低，检测到的物体越多")
    else:
        print("⚠️  sample.jpg 不存在，跳过此演示")


def demo_different_models():
    """演示3：不同模型对比"""
    print_section("演示3️⃣：不同模型的性能")
    
    print("📝 说明：")
    print("  - YOLOv8 有多个版本，大小和精度不同")
    print("  - nano (小) → 最快，精度低")
    print("  - medium (中) → 平衡")
    print("  - xlarge (大) → 最慢，精度高\n")
    
    models_info = {
        'yolov8n.pt': ('Nano', '3.2MB', '最快'),
        'yolov8m.pt': ('Medium', '91.4MB', '推荐'),
    }
    
    if Path('sample.jpg').exists():
        print("用不同模型检测同一图像：\n")
        
        for model_file, (name, size, note) in models_info.items():
            # 检查模型是否存在，否则跳过（大模型不一定下载了）
            if model_file == 'yolov8m.pt':
                print(f"  {name:12} ({size:10}) [{note}]  - 跳过(避免过长)")
                continue
            
            print(f"  加载 {name:12} ({size:10}) [{note}]...")
            model = YOLO(model_file)
            
            results = model('sample.jpg', conf=0.5, verbose=False)
            for result in results:
                count = len(result.boxes)
                print(f"    → 检测到 {count} 个物体")
    else:
        print("⚠️  sample.jpg 不存在，跳过此演示")


def demo_custom_parameters():
    """演示4：自定义参数"""
    print_section("演示4️⃣：自定义参数")
    
    print("📝 说明：")
    print("  - 可以调整多个参数优化检测")
    print("  - imgsz: 输入分辨率(416/640/1280)")
    print("  - iou: 非最大值抑制阈值")
    print("  - max_det: 最多检测物体个数\n")
    
    model = YOLO('yolov8n.pt')
    
    if Path('sample.jpg').exists():
        print("用不同参数组合检测：\n")
        
        # 参数组合
        params = [
            {'name': '默认', 'imgsz': 640, 'conf': 0.5},
            {'name': '高精度', 'imgsz': 1280, 'conf': 0.6},
            {'name': '高速', 'imgsz': 416, 'conf': 0.4},
        ]
        
        for p in params:
            print(f"  方案《{p['name']}》 - imgsz={p['imgsz']}, conf={p['conf']}")
            results = model('sample.jpg', imgsz=p['imgsz'], conf=p['conf'], verbose=False)
            for result in results:
                count = len(result.boxes)
                print(f"    → 检测到 {count} 个物体\n")
    else:
        print("⚠️  sample.jpg 不存在，跳过此演示")


def demo_code_examples():
    """演示5：代码示例"""
    print_section("演示5️⃣：实用代码示例")
    
    print("💻 示例1：简单图像检测\n")
    print("""    from ultralytics import YOLO
    
    model = YOLO('yolov8n.pt')
    results = model('photo.jpg')
    
    for result in results:
        print(f"检测到: {len(result.boxes)} 个物体")
    """)
    
    print("\n💻 示例2：调整参数\n")
    print("""    results = model('photo.jpg', conf=0.7, imgsz=1280)
    # conf 越高，越严格
    # imgsz 越大，检测越细致（但速度慢）
    """)
    
    print("\n💻 示例3：处理检测结果\n")
    print("""    for result in results:
        for box in result.boxes:
            class_name = result.names[int(box.cls[0])]
            confidence = float(box.conf[0])
            x1, y1, x2, y2 = box.xyxy[0]
            
            print(f"{class_name}: {confidence:.2%}")
            print(f"位置: ({x1}, {y1}) - ({x2}, {y2})")
    """)
    
    print("\n💻 示例4：批量处理\n")
    print("""    from pathlib import Path
    
    for img_file in Path('images/').glob('*.jpg'):
        results = model(str(img_file))
        print(f"处理: {img_file}")
    """)


def demo_usage_workflow():
    """演示6：典型工作流"""
    print_section("演示6️⃣：典型使用工作流")
    
    print("📋 步骤1：识别问题\n")
    print("""  问题：我想检测照片中的人和车
  决定：使用YOLOv8的预训练模型（默认可检测80种物体）
    """)
    
    print("📋 步骤2：准备环境\n")
    print("""  python interactive_detect.py
    """)
    
    print("📋 步骤3：运行检测\n")
    print("""  选择菜单选项 1
  输入图像路径
  设置置信度（0.5推荐）
    """)
    
    print("📋 步骤4：分析结果\n")
    print("""  查看输出：
    ✓ 检测到 5 个物体
    1. person: 95%
    2. car: 87%
    ...
    
  查看结果图：result_photo.jpg
    """)
    
    print("📋 步骤5：优化参数\n")
    print("""  如果误检过多 → 提高 conf (0.5 → 0.8)
  如果漏检较多 → 降低 conf 或增加 imgsz
  如果需要更准确 → 更换为 medium/large 模型
    """)


def main():
    """主程序"""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 15 + "🎓 YOLOv8 自动演示脚本 " + " " * 28 + "║")
    print("║" + " " * 68 + "║")
    print("║" + " " * 10 + "这个脚本展示了YOLOv8的各种使用方法和最佳实践" + " " * 14 + "║")
    print("╚" + "=" * 68 + "╝\n")
    
    try:
        # 演示各个功能
        demo_basic_detection()
        input("\n按 Enter 继续下一个演示...")
        
        demo_confidence_comparison()
        input("\n按 Enter 继续下一个演示...")
        
        demo_different_models()
        input("\n按 Enter 继续下一个演示...")
        
        demo_custom_parameters()
        input("\n按 Enter 继续下一个演示...")
        
        demo_code_examples()
        input("\n按 Enter 继续下一个演示...")
        
        demo_usage_workflow()
        
        # 总结
        print_section("总结")
        print("✅ 你现在已经了解了：\n")
        print("  1. 基础图像检测的工作原理")
        print("  2. 如何调整置信度参数影响结果")
        print("  3. 不同模型的性能权衡")
        print("  4. 如何自定义参数优化检测")
        print("  5. 如何编写代码使用YOLOv8")
        print("  6. 典型的工作流程")
        
        print("\n🚀 下一步建议：\n")
        print("  1. 运行 python interactive_detect.py 完整体验")
        print("  2. 尝试检测你自己的图像")
        print("  3. 调整参数找到最优效果")
        print("  4. 尝试视频和摄像头检测")
        
        print("\n📚 相关文件：\n")
        print("  - QUICK_START.md    : 快速开始指南")
        print("  - USAGE_GUIDE.md    : 详细使用指南")
        print("  - detect.py         : 简化版检测脚本")
        print("  - interactive_detect.py : 交互式工具")
        
        print("\n祝你使用愉快！🎉\n")
        
    except KeyboardInterrupt:
        print("\n\n演示被中断")
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
