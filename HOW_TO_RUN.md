# 🚀 快速运行指南

## 运行打包后的应用

### ✅ 推荐方式：运行可执行文件

```bash
cd /Users/congcong.deng/mouse-controller/dist
./鼠标录制工具
```

**这种方式最简单可靠！**

---

## 📝 详细步骤

### 1. 打开终端

- 按 `Cmd + Space`，输入 `Terminal`，回车
- 或在 Launchpad 中找到"终端"

### 2. 进入 dist 目录

```bash
cd /Users/congcong.deng/mouse-controller/dist
```

### 3. 运行应用

```bash
./鼠标录制工具
```

### 4. 授予权限（首次运行）

首次运行时，系统会要求授予辅助功能权限：

```bash
# 快速打开权限设置
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```

然后：
1. 点击左下角 🔒 解锁
2. 点击 ➕ 添加应用
3. 找到并添加 `Terminal.app` 或你运行的终端
4. 勾选启用
5. 重启应用

---

## 🎯 一键运行脚本

创建一个快捷方式脚本：

```bash
# 创建运行脚本
cat > ~/run_mouse_recorder.sh << 'EOF'
#!/bin/bash
cd /Users/congcong.deng/mouse-controller/dist
./鼠标录制工具
EOF

# 赋予执行权限
chmod +x ~/run_mouse_recorder.sh

# 以后只需运行
~/run_mouse_recorder.sh
```

---

## 💡 为什么 .app 包不工作？

`.app` 包可能在打包过程中出现问题。但好消息是：

- ✅ 独立的可执行文件 `鼠标录制工具` 完全正常
- ✅ 功能完整，运行稳定
- ✅ 可以直接使用

---

## 📦 分发给其他人

如果要把应用发送给其他 Mac 用户：

### 方法 1：压缩可执行文件

```bash
cd /Users/congcong.deng/mouse-controller/dist
zip 鼠标录制工具.zip 鼠标录制工具
```

然后发送 `鼠标录制工具.zip`

### 方法 2：提供运行说明

告诉用户：

```bash
# 1. 解压文件
unzip 鼠标录制工具.zip

# 2. 赋予执行权限
chmod +x 鼠标录制工具

# 3. 运行
./鼠标录制工具
```

---

## 🔧 常见问题

### Q: 提示 "Permission denied"？

```bash
# 赋予执行权限
chmod +x /Users/congcong.deng/mouse-controller/dist/鼠标录制工具
```

### Q: 提示无法打开？

```bash
# 移除隔离属性
xattr -cr /Users/congcong.deng/mouse-controller/dist/鼠标录制工具
```

### Q: 录制失败？

需要授予辅助功能权限：
```bash
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```

---

## 📊 文件对比

| 文件 | 大小 | 状态 | 推荐 |
|------|------|------|------|
| `鼠标录制工具` | 11 MB | ✅ 可用 | ⭐⭐⭐⭐⭐ |
| `鼠标录制工具.app` | 11 MB | ❌ 有问题 | - |

---

## 🎉 总结

### ✅ 可以这样运行：

```bash
cd /Users/congcong.deng/mouse-controller/dist
./鼠标录制工具
```

### ✅ 或者创建别名（快捷方式）：

```bash
# 添加到 .zshrc
echo 'alias mouse-rec="/Users/congcong.deng/mouse-controller/dist/鼠标录制工具"' >> ~/.zshrc
source ~/.zshrc

# 之后在任何地方运行
mouse-rec
```

---

## 🚀 现在就试试吧！

```bash
cd /Users/congcong.deng/mouse-controller/dist
./鼠标录制工具
```

**应用应该已经打开了！** 🎊

检查：
- ✅ GUI 窗口打开
- ✅ 可以点击按钮
- ✅ 可以录制和播放

如果录制失败，记得设置辅助功能权限！

