# 🖱️ 鼠标录制回放工具

一个简单轻量的跨平台鼠标操作录制和回放工具，支持 Windows、macOS 和 Linux。

> ⚠️ **macOS 用户注意**：如果遇到录制失败，请查看 [快速修复指南](QUICK_FIX_GUIDE.md) 解决权限问题（5分钟搞定）

## ✨ 功能特性

- 🎥 **录制鼠标操作**：记录鼠标移动、点击、滚轮等所有操作
- ▶️ **回放操作**：精确按时间轴回放录制的鼠标操作
- 📋 **事件列表**：可视化显示所有录制的事件（新功能）
- 🎯 **选择播放**：选择任意事件播放到该位置（新功能）
- ⌨️ **快捷键控制**：按 F8 键快速停止播放（新功能）
- 🔄 **循环播放**：支持无限循环自动回放
- ⚡ **速度控制**：可调节回放速度（0.5x - 2.0x）
- 💾 **保存/加载**：录制内容可保存为文件，方便后续使用
- 🎨 **简洁GUI**：直观的图形界面，操作简单
- 🌍 **跨平台**：支持 Windows、macOS、Linux

> 💡 **新功能说明**：查看 [新功能使用指南](NEW_FEATURES_GUIDE.md) 了解事件列表、选择播放和快捷键的详细用法

## 🚀 快速开始

### 1. 安装依赖

```bash
# 普通 Python 环境
pip install -r requirements.txt

# Anaconda/Miniconda 环境（推荐）
python -m pip install -r requirements.txt
```

> 💡 **Anaconda 用户**：详见 [Anaconda 设置指南](ANACONDA_SETUP.md)

### 2. 运行程序

```bash
# 普通 Python 环境
python main.py

# 或在某些系统上
python3 main.py
```

### 3. macOS 权限检查（必须）

如果在 macOS 上遇到录制失败的问题，运行权限检查工具：

```bash
python check_permissions.py
```

该工具会：
- 自动检测是否有辅助功能权限
- 提供详细的权限设置指南
- 可直接打开系统设置页面

## 📖 使用说明

### 录制鼠标操作

1. 点击 **"🔴 开始录制"** 按钮
2. 执行你想要录制的鼠标操作
3. 点击 **"⏹️ 停止录制"** 结束录制

### 回放鼠标操作

1. 完成录制后，选择是否 **"循环播放"**
2. 选择回放速度（0.5x - 2.0x）
3. 点击 **"▶️ 开始回放"** 开始自动回放
4. 需要时点击 **"⏹️ 停止回放"** 停止

### 保存和加载

- **💾 保存录制**：将当前录制保存为 JSON 文件
- **📂 加载录制**：从文件加载之前的录制
- **🗑️ 清空**：清空当前录制内容

## 🛠️ 技术栈

- **Python 3.7+**
- **pynput**：跨平台的鼠标/键盘控制库
- **tkinter**：Python 内置的 GUI 库

## 📦 打包为可执行文件

如果想要打包成独立的可执行文件（不需要 Python 环境）：

### 安装 PyInstaller

```bash
pip install pyinstaller
```

### Windows 打包

```bash
pyinstaller --onefile --windowed --name="鼠标录制回放工具" --icon=icon.ico main.py
```

### macOS 打包

```bash
pyinstaller --onefile --windowed --name="MouseRecorder" main.py
```

### Linux 打包

```bash
pyinstaller --onefile --name="mouse-recorder" main.py
```

打包后的可执行文件在 `dist` 目录中。

## 📝 使用场景

- 🎮 **游戏自动化**：自动执行重复的游戏操作
- 🧪 **软件测试**：回放用户操作场景
- 📊 **演示录制**：记录操作步骤用于教学
- 🔄 **重复任务**：自动化日常重复的鼠标操作
- 🎯 **批量操作**：批量执行相同的操作流程

## ⚠️ 注意事项

1. **权限要求**：
   
   **macOS 用户必读**：
   - 本程序需要「辅助功能」权限才能录制鼠标操作
   - 首次运行时会弹出权限提示
   - 如果录制失败，请按以下步骤操作：
     1. 打开「系统设置」（或「系统偏好设置」）
     2. 进入「隐私与安全性」→「辅助功能」
     3. 点击左下角的锁图标解锁
     4. 在右侧列表中找到 `Python` 或 `Terminal.app`，并勾选
     5. 如果列表中没有，点击 `+` 号手动添加：
        - 对于 Homebrew Python: `/opt/homebrew/bin/python3`
        - 对于系统 Python: `/usr/bin/python3`
        - 对于 Terminal: `/System/Applications/Utilities/Terminal.app`
     6. 重启本程序
   
   **Linux 用户**：
   - 部分发行版可能需要 root 权限
   - Ubuntu/Debian 用户可能需要安装: `sudo apt-get install python3-tk python3-dev`

2. **屏幕分辨率**：
   - 录制和回放最好在相同分辨率下进行
   - 不同分辨率可能导致坐标偏移

3. **安全使用**：
   - 注意保护录制文件的安全
   - 谨慎回放包含敏感操作的录制

## 🔧 故障排除

遇到问题？请查看 [故障排除指南](TROUBLESHOOTING.md)，其中包含：
- macOS 录制失败的解决方案
- 权限设置详细步骤
- 常见错误及解决方法
- Linux 特定问题
- 回放问题调试

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

---

**提示**：首次运行时，杀毒软件可能会警告，这是因为程序需要控制鼠标。请放心使用，代码完全开源透明。
