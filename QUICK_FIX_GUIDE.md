# 🚀 快速修复指南

## macOS 录制失败 - 快速解决

### 第一步：运行检查工具

```bash
python check_permissions.py
```

### 第二步：查看结果

#### 如果看到 ✅ 成功
```
✅ 成功！捕获了 5 个鼠标移动事件
🎉 权限配置正确，录制功能应该可以正常工作！
```
**→ 恭喜！可以直接使用程序了**

#### 如果看到 ⚠️ 未捕获事件
```
⚠️ 未捕获到任何鼠标事件
```
**→ 需要设置权限，请继续第三步**

### 第三步：设置权限（5分钟）

#### 方法 A：图文指引

1. 点击 Mac 屏幕左上角的  图标
2. 选择「系统设置」
3. 点击左侧「隐私与安全性」
4. 点击右侧「辅助功能」
5. 点击左下角的 🔒 解锁（输入密码）
6. 查看列表中是否有以下应用：
   - `python` 或 `Python`
   - `Terminal` 或 `Terminal.app`
7. 如果有，确保已勾选 ✅
8. 如果没有：
   - 点击列表下方的 ➕ 按钮
   - 按 `Command + Shift + G` 输入路径
   - 根据你的 Python 版本输入：
     * Anaconda: `/opt/anaconda3/bin/python`
     * Homebrew: `/opt/homebrew/bin/python3`
     * 系统: `/usr/bin/python3`
   - 点击「打开」
   - 确保新添加的项已勾选 ✅
9. 关闭系统设置

#### 方法 B：快捷键路径

1. 按 `Command + 空格` 打开 Spotlight
2. 输入 `terminal`，打开终端
3. 在终端中输入以下命令（会打开系统设置）：
```bash
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```
4. 按照方法 A 的步骤 5-9 操作

### 第四步：验证修复

```bash
# 重新运行检查工具
python check_permissions.py
```

应该会看到：
```
✅ 成功！捕获了 X 个鼠标移动事件
```

### 第五步：开始使用

```bash
python main.py
```

点击「🔴 开始录制」，移动鼠标，应该可以看到「事件数量」增加了！

---

## 仍然无法工作？

### 尝试以下步骤：

#### 1. 完全重启 Terminal
```bash
# 关闭所有终端窗口
# 重新打开 Terminal
# 再次运行程序
cd /Users/congcong.deng/mouse-controller
python main.py
```

#### 2. 检查 Python 路径
```bash
which python
which python3
```

确保系统设置中添加的路径与上述命令显示的路径一致。

#### 3. 使用不同的 Python
```bash
# 如果你用的是 Anaconda
conda deactivate
python3 main.py

# 或者激活特定环境
conda activate base
python main.py
```

#### 4. 添加多个 Python 路径

在系统设置的辅助功能中同时添加：
- `/opt/anaconda3/bin/python` (Anaconda)
- `/opt/homebrew/bin/python3` (Homebrew)
- `/usr/bin/python3` (系统)
- `/System/Applications/Utilities/Terminal.app` (终端)

#### 5. 重启 Mac

某些情况下，权限更改需要重启才能生效。

---

## 常见问题速查

### Q: 我已经授权了，为什么还是不行？

**A**: 可能原因：
1. 授权的 Python 路径不对 → 运行 `which python` 检查
2. 需要重启 Terminal → 完全关闭后重新打开
3. 系统缓存 → 重启 Mac

### Q: 我找不到"辅助功能"选项

**A**: 路径可能因 macOS 版本不同：
- **macOS 13+**: 系统设置 → 隐私与安全性 → 辅助功能
- **macOS 12-**: 系统偏好设置 → 安全性与隐私 → 隐私 → 辅助功能

### Q: 点 + 号后找不到 Python 文件

**A**: 
1. 在文件选择器中按 `Command + Shift + G`
2. 输入完整路径（如 `/opt/anaconda3/bin/python`）
3. 按回车
4. 点击「打开」

### Q: 列表中的 Python 是灰色的，无法勾选

**A**: 
1. 确保已点击 🔒 解锁
2. 输入管理员密码
3. 如果还是灰色，尝试删除后重新添加

### Q: 回放时鼠标位置不对

**A**: 这是不同的问题，查看 [故障排除指南](TROUBLESHOOTING.md) 中的"回放位置不准确"章节。

---

## 视觉指引

### 系统设置位置（macOS 13+）

```
 → 系统设置
   └─ 隐私与安全性
      └─ 辅助功能
         ├─ 🔒 (点击解锁)
         └─ 应用列表
            ├─ [ ✓ ] Python
            ├─ [ ✓ ] Terminal
            └─ [   ] 其他应用...
```

### 添加应用流程

```
辅助功能页面
   └─ 点击 ➕ 
      └─ Command + Shift + G
         └─ 输入 Python 路径
            └─ 回车 → 打开
               └─ 确保勾选 ✅
```

---

## 获取更多帮助

- 📖 [完整故障排除指南](TROUBLESHOOTING.md)
- 📖 [项目 README](README.md)
- 🐛 [提交 Issue](https://github.com/你的用户名/mouse-controller/issues)

---

**最后更新**: 2025-11-19

