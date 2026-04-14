# -*- coding: utf-8 -*-
"""
满屏问候弹窗程序
运行后会弹出多个精美窗口，每个显示不同的问候语
"""

import tkinter as tk
from tkinter import font as tkfont
import random
import threading
import time

# 问候语列表
GREETINGS = [
    "想你了 💕",
    "吃饭了吗 🍚",
    "今天过得怎么样？ 🌸",
    "记得多喝水 💧",
    "早点休息哦 🌙",
    "加油！你很棒！ 💪",
    "今天也要开心呀 ☀️",
    "想见你一面 🏃",
    "别太累了 ❤️",
    "有我在呢 🤗",
    "愿你今天好运 ✨",
    "保持微笑 😄",
    "今天也要努力呀 📚",
    "注意身体哦 🏥",
    "愿你被世界温柔以待 🌷",
]

# 窗口配置
WINDOW_COUNT = 15  # 弹窗数量
WIDTH = 400
HEIGHT = 250

# 颜色主题
COLORS = [
    {"bg": "#FFB6C1", "fg": "#8B0000"},  # 浅粉红
    {"bg": "#E6E6FA", "fg": "#4B0082"},  # 薰衣草
    {"bg": "#F0FFF0", "fg": "#006400"},  # 薄荷绿
    {"bg": "#FFF8DC", "fg": "#8B4513"},  # 玉米丝色
    {"bg": "#E0FFFF", "fg": "#008B8B"},  # 浅蓝绿
    {"bg": "#FFE4E1", "fg": "#DC143C"},  # 玫瑰红
    {"bg": "#F5F5DC", "fg": "#556B2F"},  # 米色
    {"bg": "#FDF5E6", "fg": "#8B008B"},  # 老蕾丝色
    {"bg": "#F0F8FF", "fg": "#4169E1"},  # 爱丽丝蓝
    {"bg": "#FFF0F5", "fg": "#C71585"},  # 浅玫瑰红
    {"bg": "#E8F5E9", "fg": "#2E7D32"},  # 极浅绿
    {"bg": "#FFF3E0", "fg": "#E65100"},  # 浅橙
    {"bg": "#F3E5F5", "fg": "#7B1FA2"},  # 浅紫
    {"bg": "#E3F2FD", "fg": "#1565C0"},  # 浅蓝
    {"bg": "#FFEBEE", "fg": "#C62828"},  # 浅红
]


class GreetingWindow:
    """单个问候窗口"""

    def __init__(self, root, text, color_theme, app):
        self.root = root
        self.text = text
        self.color = color_theme
        self.app = app

        # 设置窗口属性
        self.root.overrideredirect(True)  # 无边框窗口
        self.root.configure(bg=self.color["bg"])

        # 获取屏幕尺寸
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # 随机位置
        x = random.randint(50, screen_width - WIDTH - 50)
        y = random.randint(50, screen_height - HEIGHT - 50)

        self.root.geometry(f"{WIDTH}x{HEIGHT}+{x}+{y}")

        # 创建精美UI
        self.create_ui()

        # 添加拖动功能
        self.bind_drag()

        # 随机飘动效果
        self.drift_enabled = True
        self.drift()

    def create_ui(self):
        """创建精美UI界面"""
        # 主容器
        main_frame = tk.Frame(self.root, bg=self.color["bg"], padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')

        # 外边框框
        outer_border = tk.Frame(
            main_frame,
            bg=self.color["bg"],
            highlightthickness=3,
            highlightcolor=self.color["fg"],
            highlightbackground=self.color["fg"],
            bd=0
        )
        outer_border.pack(expand=True, fill='both', padx=5, pady=5)

        # 内部边框
        inner_border = tk.Frame(
            outer_border,
            bg=self.color["fg"],
            bd=0
        )
        inner_border.pack(expand=True, fill='both', padx=3, pady=3)

        # 内容容器
        content = tk.Frame(inner_border, bg=self.color["bg"], bd=0)
        content.pack(expand=True, fill='both')

        # 顶部装饰线
        line_frame = tk.Frame(content, bg=self.color["fg"], height=4)
        line_frame.pack(fill='x', pady=(0, 15))

        # 问候语标签
        greeting_font = tkfont.Font(
            family="微软雅黑",
            size=24,
            weight=tkfont.BOLD
        )
        greeting_label = tk.Label(
            content,
            text=self.text,
            font=greeting_font,
            fg=self.color["fg"],
            bg=self.color["bg"],
            wraplength=WIDTH - 80,
            justify='center'
        )
        greeting_label.pack(expand=True)

        # 底部装饰线
        bottom_line = tk.Frame(content, bg=self.color["fg"], height=4)
        bottom_line.pack(fill='x', pady=(15, 0))

        # 关闭按钮
        close_btn = tk.Button(
            content,
            text="×",
            font=("Arial", 20, "bold"),
            fg=self.color["fg"],
            bg=self.color["bg"],
            bd=0,
            cursor="hand2",
            command=self.root.destroy,
            activebackground=self.color["fg"],
            activeforeground=self.color["bg"],
            width=3,
            height=1
        )
        close_btn.pack(side='bottom', pady=(10, 0))

    def bind_drag(self):
        """绑定拖动功能"""
        self.root.bind("<Button-1>", self.click)
        self.root.bind("<B1-Motion>", self.drag)

    def click(self, event):
        self.x = event.x
        self.y = event.y

    def drag(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def drift(self):
        """窗口飘动效果"""
        if not self.drift_enabled:
            return

        try:
            # 随机移动一点点
            x = self.root.winfo_x() + random.randint(-3, 3)
            y = self.root.winfo_y() + random.randint(-3, 3)

            # 确保窗口在屏幕内
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()

            x = max(0, min(x, screen_width - WIDTH))
            y = max(0, min(y, screen_height - HEIGHT))

            self.root.geometry(f"+{x}+{y}")

            # 随机间隔后继续飘动
            delay = random.uniform(0.05, 0.15)
            self.root.after(int(delay * 1000), self.drift)
        except:
            pass


class GreetingApp:
    """问候弹窗应用"""

    def __init__(self):
        self.windows = []

    def create_window_thread(self, text, color_theme, app):
        """在独立线程中创建窗口"""
        root = tk.Tk()
        window = GreetingWindow(root, text, color_theme, app)

        # ESC键关闭所有窗口
        root.bind('<Escape>', lambda e: self.destroy_all())
        root.protocol("WM_DELETE_WINDOW", lambda: self.on_window_close(root))

        root.mainloop()

    def on_window_close(self, root):
        """当有窗口关闭时"""
        root.destroy()

    def destroy_all(self):
        """关闭所有窗口并退出"""
        import os
        os._exit(0)

    def run(self):
        """运行应用"""
        threads = []

        for i in range(WINDOW_COUNT):
            text = random.choice(GREETINGS)
            color = random.choice(COLORS)

            t = threading.Thread(
                target=self.create_window_thread,
                args=(text, color, self)
            )
            t.daemon = True
            t.start()
            threads.append(t)

            # 窗口错开弹出
            time.sleep(0.15)

        # 等待所有窗口被关闭
        for t in threads:
            while t.is_alive():
                time.sleep(0.5)


def main():
    print("=" * 50)
    print("   满屏问候弹窗程序")
    print("   按 ESC 可退出所有窗口")
    print("=" * 50)

    app = GreetingApp()
    app.run()


if __name__ == "__main__":
    main()
