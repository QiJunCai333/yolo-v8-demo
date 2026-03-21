"""图像检测集成测试"""

import pytest
import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import Config


class TestImageDetection:
    """图像检测功能测试"""
    
    def test_image_file_validation(self, sample_image_path):
        """验证图像文件存在"""
        assert os.path.exists(sample_image_path)
        assert sample_image_path.endswith(('.jpg', '.jpeg', '.png'))
    
    def test_output_file_prefix_constant(self):
        """验证输出文件前缀常数"""
        assert hasattr(Config, 'OUTPUT_IMAGE_PREFIX')
        assert Config.OUTPUT_IMAGE_PREFIX == "result_"
        assert Config.OUTPUT_IMAGE_EXT == ".jpg"
    
    def test_confidence_threshold_values(self):
        """验证置信度阈值值"""
        assert 0.0 <= Config.CONFIDENCE_MIN <= 1.0
        assert 0.0 <= Config.CONFIDENCE_MAX <= 1.0
        assert Config.CONFIDENCE_MIN < Config.CONFIDENCE_MAX
    
    @pytest.mark.skip(reason="需要实际yolo模型，跳过以加快测试")
    def test_detect_image_basic(self, sample_image_path):
        """验证基础图像检测工作"""
        pass
    
    @pytest.mark.skip(reason="需要模型初始化，跳过以加快测试")
    def test_confidence_threshold_filtering(self):
        """验证置信度阈值过滤"""
        pass
    
    @pytest.mark.skip(reason="需要实际检测结果绘制")
    def test_output_annotation_file_created(self, sample_image_path, temp_output_dir):
        """验证输出标注文件被创建"""
        pass
