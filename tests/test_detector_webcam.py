"""网摄实时检测单元测试（使用mock）"""

import pytest
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import Config


class TestWebcamDetection:
    """网摄检测（mock测试）"""
    
    def test_webcam_config_valid(self):
        """验证网摄配置参数有效"""
        assert Config.WEBCAM_WIDTH > 0
        assert Config.WEBCAM_HEIGHT > 0
        assert Config.WEBCAM_FPS > 0
        assert Config.WEBCAM_INIT_RETRIES >= 1
    
    def test_webcam_dimensions(self):
        """验证网摄分辨率配置"""
        assert Config.WEBCAM_WIDTH == 640
        assert Config.WEBCAM_HEIGHT == 480
    
    def test_mock_webcam_frame_generation(self, mock_webcam):
        """验证mock网摄能生成假帧"""
        frame = mock_webcam(with_detections=False)
        assert frame is not None
        assert frame.shape == (Config.WEBCAM_HEIGHT, Config.WEBCAM_WIDTH, 3)
    
    def test_mock_yolo_detection(self, mock_yolo_model):
        """验证mock YOLO模型返回检测结果"""
        results = mock_yolo_model(None)
        assert results is not None
        assert hasattr(results, 'boxes')
        assert hasattr(results.boxes, 'cls')
        assert hasattr(results.boxes, 'conf')
    
    def test_consecutive_failure_threshold(self):
        """验证连续失败阈值设置"""
        assert Config.MAX_CONSECUTIVE_FAILURES == 10
    
    def test_cannon_blast_config(self):
        """验证炮弹动画配置"""
        assert Config.CANNON_BLAST_SIZE > 0
        assert isinstance(Config.CANNON_COLORS, dict)
        assert 'cup' in Config.CANNON_COLORS
        assert 'bottle' in Config.CANNON_COLORS
        assert 'glass' in Config.CANNON_COLORS
    
    @pytest.mark.skip(reason="需要真实网摄硬件或完整mock")
    def test_webcam_cup_detection_trigger(self):
        """验证杯子检测触发炮弹动画"""
        pass
    
    @pytest.mark.skip(reason="需要完整集成测试环境")
    def test_webcam_frame_save(self):
        """验证网摄帧保存功能"""
        pass
