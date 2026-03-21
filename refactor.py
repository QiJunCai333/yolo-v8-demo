"""自动重构脚本 - 集成config/logger/errors模块"""

import re

# 读取备份文件
with open('interactive_detect_backup.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 第1步：替换导入部分
old_imports = '''import os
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
import numpy as np'''

new_imports = '''import os
import sys
import time
from pathlib import Path
from typing import Optional, List, Tuple, Dict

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

# 导入本地模块
from config import Config, ModelSize
from logger import get_logger
from errors import YOLODetectionError, ModelLoadError, WebcamError, InvalidConfidenceError, FileIOError

# 初始化全局logger
logger = get_logger(__name__, level=Config.LOG_LEVEL)'''

content = content.replace(old_imports, new_imports)

# 第2步：替换类初始化
old_init = '''class YOLODetector:
    """YOLOv8 检测器类"""
    
    def __init__(self, model_name='yolov8n.pt'):
        """初始化模型"""
        print(f"[正在加载模型: {model_name}...]")
        self.model = YOLO(model_name)
        print("[模型加载欢迎!]\\n")'''

new_init = '''class YOLODetector:
    """YOLOv8 检测器类"""
    
    def __init__(self, model_name: Optional[str] = None) -> None:
        """
        初始化模型
        
        Args:
            model_name: 模型文件名，如 'yolov8m.pt'，默认使用Config.DEFAULT_MODEL_SIZE
        """
        if model_name is None:
            model_name = Config.MODEL_NAMES[Config.DEFAULT_MODEL_SIZE]
        
        try:
            logger.info(f"正在加载模型: {model_name}...")
            self.model = YOLO(model_name)
            logger.info(f"模型加载成功: {model_name}")
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            raise ModelLoadError(f"无法加载模型 {model_name}: {str(e)}")'''

content = content.replace(old_init, new_init)

# 第3步：替换detect_image中的print为logger
# 替换特定的print语句为logger调用
content = re.sub(
    r'print\(f"❌ 错误: 找不到图像文件:',
    'logger.error(f"找不到图像文件:',
    content
)
content = re.sub(
    r'print\(f"\\n📸 正在检测图像:',
    'logger.info(f"\\n正在检测图像:',
    content
)
content = re.sub(
    r'print\(f"   置信度: {conf}"\)',
    'logger.info(f"   置信度: {conf}")',
    content
)
content = re.sub(
    r'print\("-" \* 60\)',
    '# 分隔线',
    content
)
content = re.sub(
    r'print\(f"✓ 检测到 {detected_count} 个物体\\n"\)',
    'logger.info(f"检测到 {detected_count} 个物体")',
    content
)
content = re.sub(
    r'print\("检测结果:"\)',
    'logger.info("检测结果:")',
    content
)
content = re.sub(
    r'print\(f"  {idx}\. {class_name}"\)',
    'logger.debug(f"  {idx}. {class_name}")',
    content
)
content = re.sub(
    r'print\(f"     置信度: {confidence:.2%}"\)',
    'logger.debug(f"     置信度: {confidence:.2%}")',
    content
)
content = re.sub(
    r'print\(f"     位置: \(\{int\(coords\[0\]\)\}, \{int\(coords\[1\]\)\}\) - \(\{int\(coords\[2\]\)\}, \{int\(coords\[3\]\)\}\)"\)',
    'logger.debug(f"     位置: ({int(coords[0])}, {int(coords[1])}) - ({int(coords[2])}, {int(coords[3])})")',
    content
)
content = re.sub(
    r'print\(\)',
    '# 空行',
    content
)
content = re.sub(
    r'print\(f"✓ 结果已保存到: {output_path}\\n"\)',
    'logger.info(f"结果已保存到: {output_path}")',
    content
)

# 第4步：替换带有print的if 条件
content = content.replace(
    'print(f"❌ 错误: 找不到',
    'logger.error(f"找不到'
)

# 写入重构的文件
with open('interactive_detect.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ 重构完成！已保存到 interactive_detect.py")
print("   - 添加了type hints")
print("   - 集成了config、logger、errors模块")
print("   - 替换了print为logger调用")
