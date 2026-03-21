# 🚀 YOLOv8 快速启动指南

## 一键启动

本项目提供了最简捷的启动方式，无需繁琐配置。

### Windows 用户

**方式1：双击启动（最简单）**
```
launch.bat
```

**方式2：命令行启动**
```powershell
# PowerShell
.\launch.bat

# 或使用Python直接启动
python launch.py
```

### Mac/Linux 用户

**方式1：命令行启动**
```bash
chmod +x launch.sh  # 首次需要授予执行权限
./launch.sh
```

**方式2：直接Python启动**
```bash
python3 launch.py
```

---

## 功能菜单说明

启动后你会看到以下菜单：

```
1️⃣  - 图像检测 (Image Detection)
     上传图像后输出检测结果（彩色框+类名+置信度）

2️⃣  - 实时摄像头检测 (Webcam Detection)
     使用摄像头进行实时目标检测

3️⃣  - 视频检测 (Video Detection)
     处理本地视频文件并输出检测结果

4️⃣  - 置信度对比 (Confidence Comparison)
     比较不同置信度阈值的检测效果

5️⃣  - 模型选择 (Model Selection)
     切换不同大小的YOLOv8模型

6️⃣  - 关于项目 (About)
     查看项目信息

0️⃣  - 退出 (Exit)
```

---

## 快速开始示例

### 1. 图像检测

```
# 选择菜单 1
请输入图像文件路径: pictures_package/3c0c1882e1381c1677298a507489e9f8.jpg

# 选择置信度（或使用默认 0.5）
# 系统会自动生成带彩色标注的结果图片
# 结果保存到: pictures_package/image_detection_results/
```

### 2. 摄像头检测

```
# 选择菜单 2
# 系统自动启动摄像头
# 快捷键：
#   - q: 退出
#   - s: 保存当前帧
```

### 3. 置信度对比

```
# 选择菜单 4
# 输入图像路径
# 自动生成 4 个不同置信度的检测结果
# 置信度: 0.3, 0.5, 0.7, 0.9
```

### 4. 切换模型

```
# 选择菜单 5
# 可选择 5 种模型大小：
#   1. Nano  (最小，最快)
#   2. Small (小)
#   3. Medium (中，推荐)   ⭐
#   4. Large (大)
#   5. X-Large (超大，最准)
```

---

## 📂 文件位置

| 类型 | 路径 | 说明 |
|------|------|------|
| 输入图像 | `pictures_package/` | 放在这里的图像可直接使用 |
| 检测结果 | `pictures_package/image_detection_results/` | 所有检测结果保存地点 |
| 测试图像 | `pictures_package/` | 样本图像供测试 |

---

## 🎯 推荐工作流

### 新手入门
1. **双击 `launch.bat`** (或运行 `./launch.sh`)
2. **选择菜单1** - 图像检测
3. **输入示例图像路径** - `pictures_package/3c0c1882e1381c1677298a507489e9f8.jpg`
4. **选择默认置信度** - 0.5（推荐）
5. **查看结果** - `pictures_package/image_detection_results/`

### 专业用户
1. **选择菜单5** - 切换所需模型
2. **根据场景选择功能** - 图像/视频/摄像头
3. **调整置信度** - 根据需求选择 0.3/0.5/0.7/0.9
4. **对比不同参数** - 使用置信度对比功能

---

## ⚙️ 环境要求

- **Python**: 3.11 或更高版本
- **内存**: 至少 2GB RAM（推荐 4GB+）
- **显卡**（可选）: NVIDIA GPU 加速更快（CUDA 11.8+）

### 首次运行

如果首次使用，脚本会自动：
1. ✅ 创建虚拟环境
2. ✅ 安装所有依赖
3. ✅ 下载YOLOv8模型

**首次加载模型可能需要1-2分钟**，请耐心等待。

---

## 🔧 故障排除

### 问题1: "找不到Python"
**解决方案**: 
- 安装 Python 3.11+
- 确保 Python 已添加到 PATH

### 问题2: "摄像头无法打开"
**解决方案**:
- 检查摄像头是否连接
- 关闭占用摄像头的其他应用（QQ、WeChat、浏览器等）
- 检查 Windows 隐私设置中的摄像头权限

### 问题3: "检测结果为空"
**解决方案**:
- 降低置信度阈值（尝试 0.3 或 0.5）
- 使用更清晰的图像
- 换一个更大的模型（Medium 或 Large）

### 问题4: "程序运行缓慢"
**解决方案**:
- 使用更小的模型（Nano 或 Small）
- 降低图像分辨率
- 使用 GPU 加速（如果有 NVIDIA GPU）

---

## 📊 性能参考

| 模型 | 大小 | 参数量 | CPU速度 | GPU速度 |
|------|------|--------|--------|--------|
| Nano | 6M | 3M | ~20ms | ~2ms |
| Small | 14M | 11M | ~50ms | ~5ms |
| Medium | 25M | 25M | ~100ms | ~10ms ⭐ |
| Large | 53M | 53M | ~200ms | ~20ms |
| X-Large | 71M | 71M | ~400ms | ~40ms |

💡 *Medium 是速度和精度的最佳平衡*

---

## 📚 更多帮助

- 📖 查看 [CHANGELOG.md](CHANGELOG.md) - 完整更新日志
- 📝 查看 [RELEASE_NOTES.md](RELEASE_NOTES.md) - 发布说明
- 🔗 GitHub: https://github.com/QiJunCai333/yolo-v8-demo

---

**祝你使用愉快！🎉**
