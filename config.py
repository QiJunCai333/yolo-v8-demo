"""配置管理模块 - 集中式常数定义"""

from typing import Dict
from enum import Enum


class ModelSize(Enum):
    """YOLO模型尺寸枚举"""
    NANO = "yolov8n"
    SMALL = "yolov8s"
    MEDIUM = "yolov8m"
    LARGE = "yolov8l"
    XLARGE = "yolov8x"


class Config:
    """所有配置常数的集中管理类"""
    
    # 模型配置
    DEFAULT_MODEL_SIZE = ModelSize.MEDIUM
    MODEL_NAMES: Dict[ModelSize, str] = {
        ModelSize.NANO: "yolov8n.pt",
        ModelSize.SMALL: "yolov8s.pt",
        ModelSize.MEDIUM: "yolov8m.pt",
        ModelSize.LARGE: "yolov8l.pt",
        ModelSize.XLARGE: "yolov8x.pt",
    }
    
    # 置信度参数
    CONFIDENCE_DEFAULT = 0.5
    CONFIDENCE_MIN = 0.0
    CONFIDENCE_MAX = 1.0
    CONFIDENCE_PRESETS = [0.3, 0.5, 0.7, 0.9]
    
    # 网摄参数
    WEBCAM_WIDTH = 640
    WEBCAM_HEIGHT = 480
    WEBCAM_FPS = 30
    WEBCAM_BUFFER_SIZE = 1
    WEBCAM_INIT_RETRIES = 3
    WEBCAM_INIT_DELAY = 1  # 秒
    WEBCAM_FRAME_RATE_CONTROL = True
    
    # 输出文件配置
    OUTPUT_IMAGE_PREFIX = "result_"
    OUTPUT_IMAGE_EXT = ".jpg"
    OUTPUT_FRAME_PREFIX = "webcam_frame_"
    OUTPUT_FRAME_EXT = ".jpg"
    
    # 日志配置
    LOG_DIR = "logs"
    LOG_FILE = "app.log"
    LOG_LEVEL = "INFO"
    
    # 动画配置（BGR格式用于OpenCV）
    CANNON_BLAST_SIZE = 100  # 像素
    CANNON_COLORS = {
        "cup": (0, 255, 255),      # 青色
        "bottle": (255, 0, 0),     # 红色
        "glass": (0, 0, 255),      # 蓝色
    }
    CANNON_BLAST_DURATION = 0.3  # 圆形持续时间动画秒数
    
    # 故障处理
    MAX_CONSECUTIVE_FAILURES = 10  # 网摄连续失败阈值
    
    # 对象类名
    OBJECT_NAMES = {
        41: "cup",
        39: "bottle", 
        40: "glass"
    }
