"""
YOLOv8 交互式检测工具 - 版本信息
"""

__version__ = "2.0.0"
__title__ = "YOLOv8 Interactive Object Detection System"
__description__ = "Interactive menu-driven YOLO v8 object detection with webcam, image, and video support"
__author__ = "YOLO Team"
__release_date__ = "2026-03-21"
__status__ = "Production Ready ✅"

# 版本历史
__version_history__ = {
    "2.0.0": {
        "date": "2026-03-21",
        "status": "Quality Optimization Release",
        "highlights": [
            "集中式配置管理模块 (config.py)",
            "结构化日志系统 (logger.py)",
            "自定义异常层级 (errors.py)",
            "全面测试套件 (23 通过测试)",
            "92-100% 代码覆盖率",
            "代码审查和修复",
        ],
        "breaking_changes": [],
        "deprecated": [],
    },
    "1.0.0": {
        "date": "2026-03-01",
        "status": "Initial Release",
        "highlights": [
            "YOLOv8 模型支持",
            "实时网摄检测",
            "图像和视频检测",
            "菜单式交互界面",
            "置信度参数调整",
        ],
    },
}

def get_version_info():
    """获取完整版本信息"""
    return {
        "version": __version__,
        "title": __title__,
        "description": __description__,
        "release_date": __release_date__,
        "status": __status__,
    }

if __name__ == "__main__":
    print(f"{__title__} v{__version__}")
    print(f"Status: {__status__}")
    print(f"Release Date: {__release_date__}")
    print(f"\nHighlights:")
    for feature in __version_history__[__version__]["highlights"]:
        print(f"  ✨ {feature}")
