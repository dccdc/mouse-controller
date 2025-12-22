# 📦 打包说明文档

## ✅ 打包成功！

你的鼠标录制工具已成功打包为 macOS 应用程序。

---

## 📂 生成的文件

打包后在 `dist/` 目录下生成了以下文件：

```
dist/
├── 鼠标录制工具.app     # macOS 应用程序包（11 MB）
└── 鼠标录制工具          # 可执行文件
```

### 推荐使用
✅ **鼠标录制工具.app** - macOS 应用程序，双击即可运行

---

## 🚀 如何使用

### 方法 1：运行 .app 应用（推荐）

```bash
# 在终端中运行
open dist/鼠标录制工具.app

# 或者在 Finder 中
# 1. 打开 dist 文件夹
# 2. 双击 "鼠标录制工具.app"
```

### 方法 2：直接运行可执行文件

```bash
cd dist
./鼠标录制工具
```

---

## ⚠️ 首次运行注意事项

### macOS 安全提示

首次运行时，macOS 可能会阻止运行，提示"无法打开，因为无法验证开发者"。

#### 解决方法：

**方法 1：允许运行（推荐）**
1. 在 Finder 中找到应用
2. **按住 Control 键**，点击应用图标
3. 选择"打开"
4. 在弹出的对话框中点击"打开"

**方法 2：修改系统设置**
1. 打开"系统设置"
2. 进入"隐私与安全性"
3. 找到被阻止的应用
4. 点击"仍要打开"

**方法 3：移除隔离属性（终端）**
```bash
cd /Users/congcong.deng/mouse-controller
xattr -cr dist/鼠标录制工具.app
```

### 权限设置

应用仍需要**辅助功能权限**才能录制鼠标：

1. 打开"系统设置" → "隐私与安全性" → "辅助功能"
2. 添加"鼠标录制工具.app"
3. 勾选启用

---

## 📦 打包命令说明

```bash
# 安装 PyInstaller
python -m pip install pyinstaller

# 打包命令
python -m PyInstaller \
  --onefile \           # 打包成单个文件
  --windowed \          # 窗口模式（macOS .app）
  --name="鼠标录制工具" \ # 应用名称
  main.py               # 入口文件
```

### 参数说明

| 参数 | 说明 |
|------|------|
| `--onefile` | 打包成单个可执行文件 |
| `--windowed` | GUI 应用（不显示终端窗口） |
| `--name` | 指定应用名称 |
| `main.py` | 主程序入口文件 |

---

## 🔧 高级打包选项

### 添加图标

```bash
python -m PyInstaller \
  --onefile \
  --windowed \
  --name="鼠标录制工具" \
  --icon=icon.icns \     # 添加图标（需要 .icns 文件）
  main.py
```

### 优化打包大小

```bash
python -m PyInstaller \
  --onefile \
  --windowed \
  --name="鼠标录制工具" \
  --exclude-module=numpy \    # 排除不需要的模块
  --exclude-module=pandas \
  main.py
```

### 打包为文件夹模式（onedir）

```bash
python -m PyInstaller \
  --onedir \            # 打包为文件夹（而非单文件）
  --windowed \
  --name="鼠标录制工具" \
  main.py
```

**优点**：
- 启动更快
- 更符合 macOS 安全要求
- 文件更新更方便

**缺点**：
- 文件夹较大
- 不如单文件便携

---

## 📋 打包后的文件结构

### onefile 模式（当前）

```
dist/
├── 鼠标录制工具.app/
│   └── Contents/
│       ├── MacOS/
│       │   └── 鼠标录制工具    # 可执行文件
│       ├── Info.plist
│       └── Resources/
└── 鼠标录制工具               # 独立可执行文件
```

### onedir 模式

```
dist/
└── 鼠标录制工具/
    ├── 鼠标录制工具           # 主程序
    ├── base_library.zip
    ├── Python                # Python 运行时
    └── _internal/            # 依赖库
        ├── pynput/
        ├── tkinter/
        └── ...
```

---

## 🎯 分发应用

### 发送给其他人

1. **压缩应用**
   ```bash
   cd dist
   zip -r 鼠标录制工具.zip 鼠标录制工具.app
   ```

2. **创建 DMG 镜像（可选）**
   ```bash
   # 使用 create-dmg 工具
   brew install create-dmg
   
   create-dmg \
     --volname "鼠标录制工具" \
     --window-pos 200 120 \
     --window-size 600 300 \
     --icon-size 100 \
     --icon "鼠标录制工具.app" 175 120 \
     --app-drop-link 425 120 \
     "鼠标录制工具-v1.0.dmg" \
     "dist/鼠标录制工具.app"
   ```

### 告知用户

发送时需要告知用户：

1. ✅ 首次运行需要允许运行（Control + 点击 → 打开）
2. ✅ 需要在系统设置中授予辅助功能权限
3. ✅ 仅支持 macOS（如需其他平台需单独打包）

---

## 🔍 故障排除

### 打包失败

**问题 1：找不到 pyinstaller 命令**
```bash
# 解决：使用 python -m PyInstaller
python -m PyInstaller --version
```

**问题 2：权限错误**
```bash
# 解决：使用完整权限
python -m pip install pyinstaller --user
```

**问题 3：模块缺失**
```bash
# 解决：确保所有依赖已安装
pip install -r requirements.txt
```

### 运行失败

**问题 1：无法打开应用**
```bash
# 解决：移除隔离属性
xattr -cr dist/鼠标录制工具.app
```

**问题 2：闪退**
```bash
# 在终端中运行查看错误
open -a Terminal dist/鼠标录制工具.app/Contents/MacOS/鼠标录制工具
```

**问题 3：权限不足**
- 在系统设置中授予辅助功能权限

---

## 📊 文件大小

| 文件 | 大小 | 说明 |
|------|------|------|
| `鼠标录制工具.app` | ~11 MB | macOS 应用包 |
| `鼠标录制工具` | ~11 MB | 独立可执行文件 |

**为什么这么大？**
- 包含完整的 Python 运行时
- 包含所有依赖库（pynput, tkinter 等）
- 可以在没有 Python 的 Mac 上运行

---

## 🚀 快速测试

```bash
# 1. 检查文件是否存在
ls -lh dist/

# 2. 测试运行
open dist/鼠标录制工具.app

# 3. 如果有问题，查看错误
dist/鼠标录制工具.app/Contents/MacOS/鼠标录制工具
```

---

## 💡 使用建议

### 开发阶段
- 使用 `python main.py` 运行（启动快，方便调试）

### 测试阶段
- 使用打包后的应用测试（模拟用户环境）

### 分发阶段
- 打包成 .app 或 .dmg 分发给用户

---

## 📝 版本管理

建议在文件名中包含版本号：

```bash
python -m PyInstaller \
  --onefile \
  --windowed \
  --name="鼠标录制工具-v1.0" \
  main.py
```

生成：`鼠标录制工具-v1.0.app`

---

## ✅ 成功标志

运行 `open dist/鼠标录制工具.app` 后：

1. ✅ 应用图标出现在 Dock
2. ✅ GUI 窗口正常打开
3. ✅ 所有功能正常工作
4. ✅ 可以录制和播放

---

## 🎉 总结

✅ **PyInstaller 已安装**  
✅ **应用打包成功**  
✅ **生成了 11 MB 的 .app 应用**  
✅ **可以直接分发给其他 Mac 用户**  

**文件位置**：`/Users/congcong.deng/mouse-controller/dist/鼠标录制工具.app`

**下一步**：
1. 测试运行应用
2. 压缩后分发
3. 或创建 DMG 镜像

---

**打包完成！🚀**

