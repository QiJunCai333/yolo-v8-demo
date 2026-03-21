"""单元测试 - YOLODetector初始化和参数验证"""

import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import Config, ModelSize
from errors import ConfigError, InvalidConfidenceError, ModelLoadError
from logger import get_logger


class TestConfig:
    """配置类测试"""
    
    def test_config_has_required_attributes(self):
        """验证Config类包含所有必需的属性"""
        required_attrs = [
            'DEFAULT_MODEL_SIZE', 'CONFIDENCE_DEFAULT', 
            'WEBCAM_WIDTH', 'WEBCAM_HEIGHT', 'LOG_DIR'
        ]
        for attr in required_attrs:
            assert hasattr(Config, attr), f"缺少属性: {attr}"
    
    def test_confidence_range_valid(self):
        """验证置信度范围有效"""
        assert Config.CONFIDENCE_MIN == 0.0
        assert Config.CONFIDENCE_MAX == 1.0
        assert Config.CONFIDENCE_DEFAULT >= Config.CONFIDENCE_MIN
        assert Config.CONFIDENCE_DEFAULT <= Config.CONFIDENCE_MAX
    
    def test_model_presets_defined(self):
        """验证模型预设已定义"""
        assert len(Config.MODEL_NAMES) >= 3  # 至少nano/small/medium
        assert Config.DEFAULT_MODEL_SIZE in [m for m in ModelSize]
    
    def test_webcam_dimensions_reasonable(self):
        """验证网摄尺寸合理"""
        assert Config.WEBCAM_WIDTH >= 320
        assert Config.WEBCAM_HEIGHT >= 240
        assert Config.WEBCAM_FPS > 0
    
    def test_confidence_presets(self):
        """验证置信度预设"""
        assert len(Config.CONFIDENCE_PRESETS) >= 3
        assert all(0.0 <= c <= 1.0 for c in Config.CONFIDENCE_PRESETS)
    
    def test_output_file_prefixes(self):
        """验证输出文件前缀"""
        assert Config.OUTPUT_IMAGE_PREFIX == "result_"
        assert Config.OUTPUT_FRAME_PREFIX == "webcam_frame_"


class TestLogger:
    """日志模块测试"""
    
    def test_logger_creates_successfully(self, logger_instance):
        """验证logger初始化成功"""
        assert logger_instance is not None
        assert logger_instance.name == "test_logger"
    
    def test_logger_has_handlers(self, logger_instance):
        """验证logger包含处理器"""
        assert len(logger_instance.handlers) > 0  # 至少console handler
    
    def test_logger_can_log_messages(self, logger_instance):
        """验证logger可以记录消息"""
        try:
            logger_instance.info("Test info message")
            logger_instance.warning("Test warning message")
            logger_instance.error("Test error message")
        except Exception as e:
            pytest.fail(f"Logger failed to log message: {e}")
    
    def test_logger_log_level_setting(self):
        """验证logger日志级别可设置"""
        debug_logger = get_logger("debug_test", level="DEBUG")
        info_logger = get_logger("info_test", level="INFO")
        
        assert debug_logger.level == 10  # DEBUG
        assert info_logger.level == 20   # INFO


class TestErrors:
    """错误类测试"""
    
    def test_error_hierarchy(self):
        """验证异常继承关系"""
        from errors import YOLODetectionError, ModelLoadError, WebcamError
        
        assert issubclass(ModelLoadError, YOLODetectionError)
        assert issubclass(WebcamError, YOLODetectionError)
    
    def test_error_can_be_raised(self):
        """验证异常可以被抛出和捕获"""
        from errors import ModelLoadError
        
        with pytest.raises(ModelLoadError):
            raise ModelLoadError("Test error")
    
    def test_error_has_docstring(self):
        """验证所有错误类有docstring"""
        from errors import ModelLoadError, WebcamError, InvalidConfidenceError, FileIOError
        
        for error_class in [ModelLoadError, WebcamError, InvalidConfidenceError, FileIOError]:
            assert error_class.__doc__ is not None
    
    def test_all_error_types_defined(self):
        """验证所有错误类型已定义"""
        from errors import (
            YOLODetectionError, ModelLoadError, WebcamError,
            InvalidConfidenceError, FileIOError, ConfigError
        )
        
        error_classes = [
            ModelLoadError, WebcamError, InvalidConfidenceError,
            FileIOError, ConfigError
        ]
        
        # 验证所有错误类都是YOLODetectionError的子类
        assert all(issubclass(ec, YOLODetectionError) for ec in error_classes)
        # 验证错误类个数
        assert len(error_classes) == 5
