"""结构化日志模块 - 彩色控制台 + 文件输出"""

import logging
import os
from datetime import datetime
from typing import Optional


class ColoredFormatter(logging.Formatter):
    """ANSI彩色日志格式化器"""
    
    COLORS = {
        'DEBUG': '\033[36m',      # 青色
        'INFO': '\033[32m',       # 绿色
        'WARNING': '\033[33m',    # 黄色
        'ERROR': '\033[31m',      # 红色
        'CRITICAL': '\033[41m\033[37m',  # 红背景 + 白字
    }
    RESET = '\033[0m'
    
    def format(self, record: logging.LogRecord) -> str:
        """使用ANSI颜色格式化日志"""
        color = self.COLORS.get(record.levelname, self.RESET)
        # [YYYY-MM-DD HH:MM:SS] [LEVEL] message
        log_format = f'{color}[%(asctime)s] [%(levelname)-8s]{self.RESET} %(message)s'
        formatter = logging.Formatter(log_format, datefmt='%Y-%m-%d %H:%M:%S')
        return formatter.format(record)


def get_logger(name: str, level: str = 'INFO') -> logging.Logger:
    """获取配置好的logger实例
    
    Args:
        name: logger名称（通常用__name__）
        level: 日志级别（DEBUG/INFO/WARNING/ERROR/CRITICAL）
    
    Returns:
        logging.Logger: 已配置的logger对象
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # 清除现有处理器，避免重复
    if logger.handlers:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
    
    # 控制台处理器（彩色输出）
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(ColoredFormatter())
    logger.addHandler(console_handler)
    
    # 文件处理器（详细输出）
    # 使用Config.LOG_DIR配置日志目录（在函数内导入避免循环依赖）
    try:
        from config import Config
        log_dir = Config.LOG_DIR
    except ImportError:
        log_dir = 'logs'  # fallback
    os.makedirs(log_dir, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d')
    log_file = os.path.join(log_dir, f'app_{timestamp}.log')
    
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(level)
    file_formatter = logging.Formatter(
        '[%(asctime)s] [%(name)s] [%(levelname)-8s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)
    
    return logger
