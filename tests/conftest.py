"""pytest配置和fixtures - 用于单元/集成测试的mock对象"""

import sys
import os
from pathlib import Path
import numpy as np
import pytest
from unittest.mock import MagicMock, patch

# 添加yolo-v8-demo到Python路径（用于导入本地模块）
# 注：此处使用sys.path.insert确保本地模块优先加载
proj_root = str(Path(__file__).parent.parent)
if proj_root not in sys.path:
    sys.path.insert(0, proj_root)

from config import Config, ModelSize
from logger import get_logger


@pytest.fixture
def mock_webcam():
    """Mock网络摄像头 - 返回虚拟帧"""
    def _mock_webcam(with_detections: bool = False):
        """生成虚拟帧(640x480x3)"""
        frame = np.random.randint(0, 256, (Config.WEBCAM_HEIGHT, Config.WEBCAM_WIDTH, 3), dtype=np.uint8)
        return frame
    
    return _mock_webcam


@pytest.fixture
def mock_yolo_model():
    """Mock YOLO模型 - 返回预制检测结果"""
    mock_model = MagicMock()
    
    # 创建虚拟Results对象
    mock_results = MagicMock()
    mock_results.boxes = MagicMock()
    mock_results.boxes.cls = np.array([0, 1, 2])  # 杯子、瓶子、玻璃杯
    mock_results.boxes.conf = np.array([0.95, 0.87, 0.72])  # 置信度
    mock_results.boxes.xyxy = np.array([[10, 10, 100, 100], [150, 150, 300, 300], [320, 320, 450, 450]])
    
    mock_model.return_value = mock_results
    mock_model.side_effect = lambda *args, **kwargs: mock_results
    
    return mock_model


@pytest.fixture
def temp_output_dir(tmp_path):
    """临时输出目录用于测试文件保存"""
    output_dir = tmp_path / "output"
    output_dir.mkdir()
    return output_dir


@pytest.fixture
def config():
    """配置对象fixture"""
    return Config


@pytest.fixture
def logger_instance():
    """日志实例fixture"""
    return get_logger("test_logger", level="DEBUG")


@pytest.fixture
def sample_image_path(tmp_path):
    """生成虚拟图像文件用于测试
    
    Returns: Path to temp image file
    """
    # 生成虚拟图像
    try:
        from PIL import Image
    except ImportError:
        pytest.skip("Pillow not installed")
    
    img_array = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
    img = Image.fromarray(img_array)
    
    img_path = tmp_path / "test_image.jpg"
    img.save(img_path)
    
    return str(img_path)
