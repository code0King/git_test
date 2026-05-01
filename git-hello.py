import tkinter as tk
from tkinter import messagebox


def create_countdown_dialog():
    root = tk.Tk()
    root.title("Hello Git")
    root.geometry("300x150")
    
    # 创建标签显示hello git
    label = tk.Label(root, text="hello git", font=("Arial", 16))
    label.pack(pady=20)
    
    # 创建倒计时标签
    countdown_label = tk.Label(root, text="", font=("Arial", 12))
    countdown_label.pack(pady=10)
    
    # 倒计时变量
    remaining_time = [10]
    
    def update_countdown():
        if remaining_time[0] > 0:
            countdown_label.config(text=f"将在 {remaining_time[0]} 秒后关闭")
            remaining_time[0] -= 1
            root.after(1000, update_countdown)
        else:
            root.destroy()
    
    # 启动倒计时
    update_countdown()
    
    # 居中显示窗口
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    create_countdown_dialog()