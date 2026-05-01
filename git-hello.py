import tkinter as tk
from tkinter import ttk


def create_countdown_dialog():
    root = tk.Tk()
    root.title("Hello Git")
    root.geometry("400x200")
    
    # 创建标签显示hello git
    label = tk.Label(root, text="hello git !", font=("Arial", 18, "bold"))
    label.pack(pady=15)
    
    # 创建倒计时标签
    countdown_label = tk.Label(root, text="", font=("Arial", 12))
    countdown_label.pack(pady=5)
    
    # 创建进度条
    progress = ttk.Progressbar(root, orient='horizontal', length=300, mode='determinate')
    progress.pack(pady=10)
    
    # 创建百分比标签
    percent_label = tk.Label(root, text="0%", font=("Arial", 10))
    percent_label.pack(pady=5)
    
    # 倒计时变量
    total_time = 10
    remaining_time = [total_time]
    
    def update_countdown():
        if remaining_time[0] > 0:
            elapsed = total_time - remaining_time[0]
            percentage = int((elapsed / total_time) * 100)
            
            countdown_label.config(text=f"将在 {remaining_time[0]} 秒后关闭")
            progress['value'] = percentage
            percent_label.config(text=f"{percentage}%")
            
            remaining_time[0] -= 1
            root.after(1000, update_countdown)
        else:
            progress['value'] = 100
            percent_label.config(text="100%")
            root.update()
            root.after(500, root.destroy)
    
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