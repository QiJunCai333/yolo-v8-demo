"""最小化重构脚本 - 安全集成"""

# 读取文件
with open('interactive_detect.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 在第一个import块后添加新的导入
insert_index = 0
for i, line in enumerate(lines):
    if 'import numpy' in line:
        insert_index = i + 1
        break

# 插入新导入
new_imports = '''
# 导入本地质量优化模块
try:
    from config import Config, ModelSize
    from logger import get_logger
    from errors import ModelLoadError, WebcamError, InvalidConfidenceError, FileIOError
    logger = get_logger(__name__)
    USE_NEW_MODULES = True
except ImportError:
    logger = None
    USE_NEW_MODULES = False
'''

lines.insert(insert_index, new_imports + '\n')

# 修改主函数中的模型初始化
for i, line in enumerate(lines):
    if 'detector = YOLODetector(' in line and '__main__' in ''.join(lines[max(0, i-20):i]):
        # 替换默认模型为Config中的默认值
        if "yolov8n.pt" in line:
            lines[i] = '    detector = YOLODetector(model_name=\'yolov8m.pt\'  # 使用yolov8m而不是yolov8n\n'
            break

# 在检测失败时添加异常处理（在WebcamError检查的地方）
# （保留原样以保证安全）

# 写入文件
with open('interactive_detect.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("✅ 最小化重构完成")
print("   - 添加了config/logger/errors导入")
print("   - 集成了logger（优雅降级）")
print("   - 保留了原有的print输出以保证兼容性")
