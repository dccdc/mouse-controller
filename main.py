"""
鼠标录制回放工具 - 主界面
支持多个录制项目管理
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import os
import sys
import platform
import json
from datetime import datetime
from recorder import MouseRecorder
from player import MousePlayer


class RecordingSession:
    """录制会话类 - 代表一次完整的录制"""
    
    def __init__(self, name, events=None, created_time=None):
        self.name = name
        self.events = events or []
        self.created_time = created_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def get_event_count(self):
        return len(self.events)
    
    def get_duration(self):
        if not self.events:
            return 0
        return self.events[-1]['timestamp']
    
    def to_dict(self):
        """转换为字典用于保存"""
        return {
            'name': self.name,
            'events': self.events,
            'created_time': self.created_time
        }
    
    @staticmethod
    def from_dict(data):
        """从字典创建会话"""
        return RecordingSession(
            name=data['name'],
            events=data.get('events', []),
            created_time=data.get('created_time')
        )


class MouseRecorderApp:
    """鼠标录制器GUI应用"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("鼠标录制回放工具")
        self.root.geometry("900x600")
        self.root.resizable(True, True)
        
        # 初始化录制器和播放器
        self.recorder = MouseRecorder()
        self.player = MousePlayer()
        
        # 录制会话列表
        self.sessions = []  # 存储所有录制会话
        self.current_session_index = None  # 当前选中的会话索引
        self.session_counter = 1  # 用于生成默认名称
        
        # 状态变量
        self.is_recording = False
        self.is_playing = False
        
        # 创建界面
        self._create_widgets()
        
        # 绑定快捷键
        self.root.bind('<F8>', self._f8_hotkey)
        
        # 检查权限（仅在 macOS 上）
        self._check_permissions()
        
        # 启动状态更新
        self._update_status()
    
    def _create_widgets(self):
        """创建界面组件"""
        # 使用 Grid 布局分为左右两部分
        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=2)
        self.root.rowconfigure(0, weight=1)
        
        # 左侧控制面板
        left_frame = tk.Frame(self.root)
        left_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        # 标题
        title_label = tk.Label(
            left_frame,
            text="🖱️ 鼠标录制回放",
            font=("Arial", 16, "bold"),
            pady=10
        )
        title_label.pack()
        
        # 信息显示区域
        info_frame = tk.LabelFrame(left_frame, text="当前状态", padx=10, pady=10)
        info_frame.pack(padx=10, pady=10, fill="x")
        
        self.status_label = tk.Label(info_frame, text="状态: 就绪", font=("Arial", 10), fg="green")
        self.status_label.pack(anchor="w", pady=2)
        
        self.session_count_label = tk.Label(info_frame, text="录制项目: 0", font=("Arial", 10))
        self.session_count_label.pack(anchor="w", pady=2)
        
        # 录制控制区域
        record_frame = tk.LabelFrame(left_frame, text="录制控制", padx=10, pady=10)
        record_frame.pack(padx=10, pady=10, fill="x")
        
        self.record_btn = tk.Button(
            record_frame,
            text="🔴 开始录制",
            command=self.toggle_recording,
            font=("Arial", 11, "bold"),
            bg="#FF6B6B",
            fg="white",
            width=18,
            height=2
        )
        self.record_btn.pack(pady=5)
        
        # 回放控制区域
        play_frame = tk.LabelFrame(left_frame, text="回放控制", padx=10, pady=10)
        play_frame.pack(padx=10, pady=10, fill="x")
        
        # 循环和速度选项
        options_frame = tk.Frame(play_frame)
        options_frame.pack(pady=5)
        
        self.loop_var = tk.BooleanVar(value=False)
        loop_check = tk.Checkbutton(
            options_frame,
            text="循环",
            variable=self.loop_var,
            font=("Arial", 10)
        )
        loop_check.pack(side="left")
        
        speed_label = tk.Label(options_frame, text="速度:", font=("Arial", 10))
        speed_label.pack(side="left", padx=(10, 5))
        
        self.speed_var = tk.StringVar(value="1.0")
        speed_combo = ttk.Combobox(
            options_frame,
            textvariable=self.speed_var,
            values=["0.5", "0.75", "1.0", "1.5", "2.0"],
            width=5,
            state="readonly"
        )
        speed_combo.pack(side="left")
        
        self.play_btn = tk.Button(
            play_frame,
            text="▶️ 播放选中",
            command=self.play_selected_session,
            font=("Arial", 11, "bold"),
            bg="#4ECDC4",
            fg="white",
            width=18,
            height=2
        )
        self.play_btn.pack(pady=5)
        
        # 快捷键提示
        hotkey_label = tk.Label(
            play_frame,
            text="提示: 按 F8 停止录制/播放",
            font=("Arial", 9),
            fg="gray"
        )
        hotkey_label.pack(pady=5)
        
        # 文件操作区域
        file_frame = tk.LabelFrame(left_frame, text="文件操作", padx=10, pady=10)
        file_frame.pack(padx=10, pady=10, fill="x")
        
        save_btn = tk.Button(
            file_frame,
            text="💾 保存全部",
            command=self.save_all_sessions,
            font=("Arial", 9),
            width=12
        )
        save_btn.pack(pady=2)
        
        load_btn = tk.Button(
            file_frame,
            text="📂 加载",
            command=self.load_sessions,
            font=("Arial", 9),
            width=12
        )
        load_btn.pack(pady=2)
        
        # 右侧录制项目列表
        right_frame = tk.Frame(self.root)
        right_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        
        # 录制项目列表标题和按钮
        title_frame = tk.Frame(right_frame)
        title_frame.pack(fill="x")
        
        list_title = tk.Label(
            title_frame,
            text="📋 录制项目列表",
            font=("Arial", 14, "bold"),
            pady=10
        )
        list_title.pack(side="left")
        
        # 项目操作按钮
        btn_frame = tk.Frame(title_frame)
        btn_frame.pack(side="right", padx=10)
        
        rename_btn = tk.Button(
            btn_frame,
            text="✏️ 重命名",
            command=self.rename_session,
            font=("Arial", 9)
        )
        rename_btn.pack(side="left", padx=2)
        
        delete_btn = tk.Button(
            btn_frame,
            text="🗑️ 删除",
            command=self.delete_session,
            font=("Arial", 9)
        )
        delete_btn.pack(side="left", padx=2)
        
        # 创建录制项目列表框架
        list_frame = tk.Frame(right_frame)
        list_frame.pack(fill="both", expand=True)
        
        # 滚动条
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        # 录制项目列表
        self.session_listbox = tk.Listbox(
            list_frame,
            font=("Arial", 11),
            yscrollcommand=scrollbar.set,
            selectmode=tk.SINGLE
        )
        self.session_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.session_listbox.yview)
        
        # 绑定选择事件
        self.session_listbox.bind('<<ListboxSelect>>', self._on_session_select)
        # 双击重命名
        self.session_listbox.bind('<Double-Button-1>', lambda e: self.rename_session())
        
        # 项目详情显示
        detail_frame = tk.LabelFrame(right_frame, text="项目详情", padx=10, pady=10)
        detail_frame.pack(fill="x", pady=10)
        
        self.session_detail_label = tk.Label(
            detail_frame,
            text="请选择一个录制项目",
            font=("Arial", 10),
            justify="left",
            anchor="w"
        )
        self.session_detail_label.pack(fill="x")
    
    def toggle_recording(self):
        """切换录制状态"""
        if not self.is_recording:
            # 开始录制
            if self.is_playing:
                messagebox.showwarning("警告", "请先停止回放！")
                return
            
            try:
                self.recorder.start_recording()
                self.is_recording = True
                self.record_btn.config(text="⏹️ 停止录制", bg="#FFA500")
                self.status_label.config(text="状态: 正在录制...", fg="red")
            except Exception as e:
                messagebox.showerror("录制错误", str(e))
                self.is_recording = False
                return
        else:
            # 停止录制
            self._stop_recording()
    
    def _stop_recording(self):
        """停止录制并创建新的会话"""
        events = self.recorder.stop_recording()
        self.is_recording = False
        self.record_btn.config(text="🔴 开始录制", bg="#FF6B6B")
        
        if events and len(events) > 0:
            # 创建新的录制会话
            session_name = f"事件{self.session_counter}"
            self.session_counter += 1
            
            new_session = RecordingSession(session_name, events)
            self.sessions.append(new_session)
            
            self._update_session_list()
            self.status_label.config(text=f"状态: 已保存 {session_name}", fg="green")
            
            # 自动选中新创建的会话
            self.session_listbox.selection_clear(0, tk.END)
            self.session_listbox.selection_set(len(self.sessions) - 1)
            self.session_listbox.see(len(self.sessions) - 1)
            self._on_session_select(None)
        else:
            self.status_label.config(text="状态: 未录制到事件", fg="orange")
    
    def play_selected_session(self):
        """播放选中的录制会话"""
        if self.is_recording:
            messagebox.showwarning("警告", "请先停止录制！")
            return
        
        if self.is_playing:
            # 如果正在播放，则停止
            self._stop_playing()
            return
        
        selection = self.session_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择一个录制项目！")
            return
        
        index = selection[0]
        if 0 <= index < len(self.sessions):
            session = self.sessions[index]
            
            if not session.events:
                messagebox.showwarning("警告", "该录制项目没有事件！")
                return
            
            loop = self.loop_var.get()
            speed = float(self.speed_var.get())
            
            success = self.player.play(session.events, loop=loop, speed=speed)
            if success:
                self.is_playing = True
                self.play_btn.config(text="⏹️ 停止播放", bg="#FF6B6B")
                status_text = f"状态: 播放 {session.name}" + ("(循环)" if loop else "")
                self.status_label.config(text=status_text, fg="blue")
    
    def _stop_playing(self):
        """停止播放"""
        self.player.stop()
        self.is_playing = False
        self.play_btn.config(text="▶️ 播放选中", bg="#4ECDC4")
        self.status_label.config(text="状态: 已停止播放", fg="green")
    
    def rename_session(self):
        """重命名选中的录制会话"""
        selection = self.session_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择一个录制项目！")
            return
        
        index = selection[0]
        if 0 <= index < len(self.sessions):
            session = self.sessions[index]
            
            new_name = simpledialog.askstring(
                "重命名项目",
                "请输入新名称:",
                initialvalue=session.name,
                parent=self.root
            )
            
            if new_name and new_name.strip():
                session.name = new_name.strip()
                self._update_session_list()
                # 保持选中状态
                self.session_listbox.selection_set(index)
                self._on_session_select(None)
    
    def delete_session(self):
        """删除选中的录制会话"""
        selection = self.session_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择一个录制项目！")
            return
        
        index = selection[0]
        if 0 <= index < len(self.sessions):
            session = self.sessions[index]
            
            result = messagebox.askyesno(
                "确认删除",
                f"确定要删除 '{session.name}' 吗？"
            )
            
            if result:
                del self.sessions[index]
                self._update_session_list()
                self.session_detail_label.config(text="请选择一个录制项目")
    
    def _on_session_select(self, event):
        """录制项目选择回调"""
        selection = self.session_listbox.curselection()
        if selection:
            index = selection[0]
            if 0 <= index < len(self.sessions):
                self.current_session_index = index
                session = self.sessions[index]
                self._show_session_detail(session)
    
    def _show_session_detail(self, session):
        """显示录制会话详情"""
        detail_text = f"项目名称: {session.name}\n"
        detail_text += f"事件数量: {session.get_event_count()}\n"
        detail_text += f"录制时长: {session.get_duration():.2f} 秒\n"
        detail_text += f"创建时间: {session.created_time}"
        
        self.session_detail_label.config(text=detail_text)
    
    def _update_session_list(self):
        """更新录制项目列表显示"""
        self.session_listbox.delete(0, tk.END)
        
        for i, session in enumerate(self.sessions):
            event_count = session.get_event_count()
            duration = session.get_duration()
            text = f"{session.name}  ({event_count}个操作, {duration:.1f}秒)"
            self.session_listbox.insert(tk.END, text)
        
        # 更新项目数量
        self.session_count_label.config(text=f"录制项目: {len(self.sessions)}")
    
    def save_all_sessions(self):
        """保存所有录制会话到文件"""
        if not self.sessions:
            messagebox.showwarning("警告", "没有可保存的录制项目！")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile="mouse_sessions.json"
        )
        
        if filename:
            try:
                data = {
                    'sessions': [s.to_dict() for s in self.sessions],
                    'session_counter': self.session_counter
                }
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                messagebox.showinfo("成功", f"已保存 {len(self.sessions)} 个录制项目")
            except Exception as e:
                messagebox.showerror("错误", f"保存失败: {str(e)}")
    
    def load_sessions(self):
        """从文件加载录制会话"""
        if self.is_recording or self.is_playing:
            messagebox.showwarning("警告", "请先停止当前操作！")
            return
        
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # 加载会话
                self.sessions = [RecordingSession.from_dict(s) for s in data.get('sessions', [])]
                self.session_counter = data.get('session_counter', len(self.sessions) + 1)
                
                self._update_session_list()
                messagebox.showinfo("成功", f"已加载 {len(self.sessions)} 个录制项目")
            except Exception as e:
                messagebox.showerror("错误", f"加载失败: {str(e)}")
    
    def _f8_hotkey(self, event):
        """F8 快捷键: 停止录制或播放"""
        if self.is_recording:
            self._stop_recording()
            self.status_label.config(text="状态: 已停止录制 (F8)", fg="orange")
        elif self.is_playing:
            self._stop_playing()
            self.status_label.config(text="状态: 已停止播放 (F8)", fg="orange")
    
    def _update_status(self):
        """定期更新状态"""
        # 检查回放是否结束
        if self.is_playing and not self.player.is_playing_now():
            self._stop_playing()
            self.status_label.config(text="状态: 播放完成", fg="green")
        
        # 每100ms更新一次
        self.root.after(100, self._update_status)
    
    def _check_permissions(self):
        """检查系统权限（macOS）"""
        if platform.system() == "Darwin":  # macOS
            msg = (
                "⚠️ macOS 权限提示\n\n"
                "本程序需要「辅助功能」权限才能录制鼠标操作。\n\n"
                "如果录制失败，请按以下步骤操作：\n"
                "1. 打开「系统设置」\n"
                "2. 进入「隐私与安全性」→「辅助功能」\n"
                "3. 确保 Python 或 Terminal.app 已被授权\n"
                "4. 重启本程序\n\n"
                "点击「确定」开始使用"
            )
            self.root.after(500, lambda: messagebox.showinfo("权限提示", msg))
    
    def on_closing(self):
        """关闭窗口时的处理"""
        if self.is_recording:
            self.recorder.stop_recording()
        if self.is_playing:
            self.player.stop()
        self.root.destroy()


def main():
    """主函数"""
    root = tk.Tk()
    app = MouseRecorderApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
