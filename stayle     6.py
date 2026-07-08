import tkinter as tk
from tkinter import ttk

def change_theme(event=None):
    theme = theme_combo.get()
    style.theme_use(theme)

root = tk.Tk()
root.title("تغییر تم Tkinter")
root.geometry("350x250")

style = ttk.Style()

# گرفتن لیست تم‌ها
themes = style.theme_names()

# عنوان
ttk.Label(root, text="انتخاب تم:", font=("Tahoma", 11)).pack(pady=10)

# Combobox انتخاب تم
theme_combo = ttk.Combobox(
    root,
    values=themes,
    state="readonly",
    font=("Tahoma", 11),
    width=20
)
theme_combo.pack()

#theme_combo.set(style.theme_use())
theme_combo.bind("<<ComboboxSelected>>", change_theme)

# ویجت‌های نمونه برای نمایش تفاوت تم‌ها
frame = ttk.Frame(root, padding=15)
frame.pack(expand=True, fill="both")

ttk.Button(frame, text="دکمه").pack(pady=5)
ttk.Entry(frame).pack(pady=5)
ttk.Combobox(frame, values=["گزینه ۱", "گزینه ۲"]).pack(pady=5)



mFONT = ("Yekan Bakh", 14)

style.configure("TCheckbutton", background="white", font = mFONT)


gender = tk.IntVar(value=1)
ttk.Radiobutton(frame, text="خانم", variable=gender, value=1).pack()
ttk.Radiobutton(frame, text="آقا", variable=gender, value=0).pack()

ttk.Checkbutton(frame, style="TCheckbutton", text="فعال").pack(pady=5)

root.mainloop()
