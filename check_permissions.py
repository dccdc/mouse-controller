#!/usr/bin/env python3
"""
macOS 权限检查工具
用于检测鼠标录制功能是否有正确的权限
"""
import platform
import sys
import subprocess
from pynput import mouse


def check_macos_permissions():
    """检查 macOS 辅助功能权限"""
    print("=" * 60)
    print("🔍 macOS 权限检查工具")
    print("=" * 60)
    print()
    
    if platform.system() != "Darwin":
        print("❌ 此工具仅适用于 macOS 系统")
        return False
    
    print(f"✓ 系统版本: {platform.mac_ver()[0]}")
    print(f"✓ Python 路径: {sys.executable}")
    print()
    
    # 测试鼠标监听
    print("🧪 测试鼠标监听功能...")
    print("   请在 3 秒内移动鼠标...")
    print()
    
    events_captured = []
    
    def on_move(x, y):
        events_captured.append((x, y))
        if len(events_captured) >= 5:
            return False  # 停止监听
    
    try:
        # 尝试创建监听器
        with mouse.Listener(on_move=on_move) as listener:
            import time
            start_time = time.time()
            while len(events_captured) < 5 and time.time() - start_time < 3:
                time.sleep(0.1)
        
        if events_captured:
            print(f"✅ 成功！捕获了 {len(events_captured)} 个鼠标移动事件")
            print()
            print("🎉 权限配置正确，录制功能应该可以正常工作！")
            return True
        else:
            print("⚠️  未捕获到任何鼠标事件")
            print_permission_instructions()
            return False
            
    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        print()
        print_permission_instructions()
        return False


def print_permission_instructions():
    """打印权限设置说明"""
    print()
    print("=" * 60)
    print("📋 权限设置说明")
    print("=" * 60)
    print()
    print("请按以下步骤授予辅助功能权限：")
    print()
    print("1. 打开「系统设置」（或「系统偏好设置」）")
    print("2. 进入「隐私与安全性」→「辅助功能」")
    print("3. 点击左下角的🔒图标解锁（需要管理员密码）")
    print("4. 在右侧列表中找到以下应用并勾选：")
    print(f"   • Python (路径: {sys.executable})")
    print("   • Terminal.app")
    print()
    print("5. 如果列表中没有，点击 + 号手动添加")
    print()
    print("6. 设置完成后，重新运行本程序测试")
    print()
    print("=" * 60)
    print()
    print("💡 提示：某些情况下，可能需要重启 Terminal 或重新登录系统")


def open_system_preferences():
    """尝试打开系统偏好设置（辅助功能）"""
    if platform.system() == "Darwin":
        try:
            # macOS Ventura 及更新版本
            subprocess.run([
                "open",
                "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
            ])
            return True
        except:
            try:
                # 旧版 macOS
                subprocess.run([
                    "open",
                    "/System/Library/PreferencePanes/Security.prefPane"
                ])
                return True
            except:
                return False
    return False


def main():
    """主函数"""
    import sys
    
    result = check_macos_permissions()
    
    print()
    if not result:
        try:
            response = input("是否打开系统设置？(y/n): ")
            if response.lower() in ['y', 'yes', '是']:
                if open_system_preferences():
                    print("✓ 已打开系统设置")
                else:
                    print("✗ 无法自动打开，请手动打开")
        except (EOFError, KeyboardInterrupt):
            print("\n跳过打开系统设置")
    
    # 只在交互式环境中等待用户输入
    if sys.stdin.isatty():
        print()
        print("按任意键退出...")
        try:
            input()
        except (EOFError, KeyboardInterrupt):
            pass


if __name__ == "__main__":
    main()

