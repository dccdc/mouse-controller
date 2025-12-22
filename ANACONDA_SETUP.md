# 🐍 Anaconda/Conda 环境设置指南

如果你使用 Anaconda 或 Miniconda，请参考本指南。

---

## ✅ 已解决的问题

### 问题 1：Python 版本兼容性
- **症状**：`TypeError: '_thread._ThreadHandle' object is not callable`
- **原因**：pynput 1.7.6 不支持 Python 3.13
- **解决**：升级到 pynput 1.8.1+

### 问题 2：Tkinter 缺失
- **症状**：`ModuleNotFoundError: No module named '_tkinter'`
- **原因**：使用了 Homebrew Python 而非 Conda Python
- **解决**：使用 `python` 命令而非 `python3`

---

## 🚀 快速启动（Anaconda 环境）

### 方法 1：直接运行（推荐）

```bash
# 确保在 conda 环境中（终端显示 (base) 或其他环境名）
python main.py
```

### 方法 2：使用启动脚本

由于你的 `run.sh` 使用 `python3`（指向 Homebrew Python），建议创建一个 conda 专用脚本：

```bash
# 创建 run_conda.sh
cat > run_conda.sh << 'EOF'
#!/bin/bash
echo "🖱️  鼠标录制回放工具 (Conda)"
echo "================================"
echo ""

# 检查是否在 conda 环境中
if [[ -z "$CONDA_DEFAULT_ENV" ]]; then
    echo "⚠️  未检测到 Conda 环境"
    echo "请先激活 conda 环境：conda activate base"
    exit 1
fi

echo "✓ Conda 环境: $CONDA_DEFAULT_ENV"
echo "✓ Python: $(python --version)"
echo ""

# 检查依赖
if ! python -c "import pynput" &> /dev/null; then
    echo "📦 正在安装依赖..."
    python -m pip install -r requirements.txt
fi

# 运行程序
echo "🚀 启动程序..."
python main.py
EOF

# 赋予执行权限
chmod +x run_conda.sh

# 运行
./run_conda.sh
```

---

## 📦 依赖管理

### 查看当前环境

```bash
# 查看 Python 版本
python --version

# 查看已安装的包
conda list | grep pynput
# 或
pip list | grep pynput

# 查看环境信息
conda info
```

### 安装/更新依赖

```bash
# 方式 1：使用 python -m pip（推荐）
python -m pip install -r requirements.txt

# 方式 2：使用 conda（如果包在 conda-forge 中）
conda install -c conda-forge pynput

# 升级 pynput
python -m pip install --upgrade pynput
```

### 当前要求

```
pynput>=1.7.7  # 支持 Python 3.13
```

---

## 🔧 常见问题

### Q1: 为什么 `python3` 命令不工作？

**A:** 在 Anaconda 环境中，应该使用 `python` 而不是 `python3`：

```bash
# ✅ 正确
python main.py

# ❌ 错误（可能指向系统 Python）
python3 main.py
```

### Q2: pip 提示权限错误怎么办？

**A:** 使用 `python -m pip` 而不是直接调用 `pip`：

```bash
# ✅ 正确
python -m pip install package_name

# ❌ 可能有权限问题
pip install package_name
```

### Q3: 如何检查我使用的是哪个 Python？

```bash
which python
# 输出应该类似: /opt/anaconda3/bin/python

which python3
# 输出可能是: /opt/homebrew/bin/python3 或 /usr/bin/python3
```

### Q4: macOS 权限问题

即使在 Anaconda 环境中，macOS 仍然需要辅助功能权限：

```bash
# 运行权限检查
python check_permissions.py

# 或直接打开系统设置
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```

需要添加的应用：
- `Terminal.app`
- 或者 `Python` (Anaconda 的 Python)

---

## 🎯 推荐工作流

### 开发环境

```bash
# 1. 创建专用环境（可选，推荐）
conda create -n mouse-controller python=3.11
conda activate mouse-controller

# 2. 安装依赖
python -m pip install -r requirements.txt

# 3. 运行程序
python main.py
```

### 生产使用

```bash
# 使用 base 环境
conda activate base
python main.py
```

---

## 📊 环境对比

| 命令 | Homebrew Python | Anaconda Python | 说明 |
|------|----------------|-----------------|------|
| `python` | ❌ 可能不存在 | ✅ conda python | conda 环境优先 |
| `python3` | ✅ brew python | ❌ 可能指向系统 | 系统路径优先 |
| `pip` | ❌ 可能冲突 | ✅ conda pip | conda 环境优先 |
| `pip3` | ✅ brew pip | ❌ 可能冲突 | 系统路径优先 |
| Tkinter | ❌ 可能缺失 | ✅ 自带 | conda 包含 |

---

## ⚠️ 重要提示

1. **不要混用环境**
   - 在 conda 环境中，使用 `python` 和 `pip`
   - 不要使用 `python3` 和 `pip3`（可能指向其他 Python）

2. **Python 3.13 兼容性**
   - 必须使用 pynput >= 1.7.7
   - 旧版本 (1.7.6) 不支持 Python 3.13

3. **权限管理**
   - macOS 仍需授予辅助功能权限
   - 无论使用哪个 Python 环境

4. **虚拟环境（可选）**
   ```bash
   # 如果想要隔离环境
   conda create -n myenv python=3.11
   conda activate myenv
   python -m pip install -r requirements.txt
   ```

---

## 🎉 成功运行的标志

运行 `python main.py` 后，你应该看到：
- ✅ GUI 窗口正常打开
- ✅ 中文字符正常显示
- ✅ 可以点击"开始录制"按钮
- ✅ 鼠标移动被正常记录

如果看到以上现象，说明环境配置成功！

---

## 📞 获取帮助

如果仍有问题：

1. 检查 Python 版本：`python --version`（应该是 3.7-3.13）
2. 检查 pynput 版本：`pip list | grep pynput`（应该是 1.7.7+）
3. 检查是否在 conda 环境：`echo $CONDA_DEFAULT_ENV`
4. 查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
5. 提交 Issue 并附上上述信息

---

**祝使用愉快！** 🎊

