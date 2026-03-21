"""自定义异常层级 - YOLO检测特定错误"""


class YOLODetectionError(Exception):
    """所有YOLO检测错误的基类"""
    pass


class ModelLoadError(YOLODetectionError):
    """模型加载失败时触发
    
    触发场景: 模型文件不存在、下载失败、GPU内存不足
    建议恢复: 检查磁盘空间、验证网络连接、尝试更小模型
    """
    pass


class WebcamError(YOLODetectionError):
    """摄像头初始化或读取失败
    
    触发场景: 摄像头不存在、驱动程序问题、被占用
    建议恢复: 检查设备连接、重启应用、尝试其他摄像头ID
    """
    pass


class InvalidConfidenceError(YOLODetectionError):
    """置信度参数超出范围
    
    触发场景: 值 < 0.0 或 > 1.0
    建议恢复: 自动夹取到 [0.0, 1.0] 范围
    """
    pass


class FileIOError(YOLODetectionError):
    """文件读取或写入失败
    
    触发场景: 文件不存在、权限不足、磁盘满
    建议恢复: 验证路径、检查权限、清理磁盘空间
    """
    pass


class ConfigError(YOLODetectionError):
    """配置验证失败
    
    触发场景: 必需常数缺失、类型不匹配
    建议恢复: 检查config.py中的必需字段
    """
    pass
