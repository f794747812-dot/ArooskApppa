import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("فرم ثبت نام")
root.geometry("400x300")
root.resizable(False, False)
root.configure(background="pink")

def submit():
    name = entry_name.get()
    lastname = entry_lastname.get()
    title = combo_title.get()
    gender = "خانم" if gender_var.get() == 1 else "آقای"

    if not name or not lastname or not title:
        label_result.config(text="لطفاً تمام فیلدها را پر کنید", foreground="#c0392b")
        return

    message = f"{gender} {title} {name} {lastname} خوش آمدید"
    label_result.config(text=message, foreground="#27ae60")


style = ttk.Style()
style.theme_use("xpnative")

FONT = ("Yekan Bakh", 14)

style.configure("Card.TFrame", background="white")
style.configure("TLabel", font=FONT, background="white")
style.configure("TEntry", font=FONT, justify="right")
style.configure("TCombobox", font=FONT, justify="left")
style.configure("TRadiobutton", font=FONT, background="white")
style.configure("TButton", font=FONT)


card = ttk.Frame(root, padding=20, style="Card.TFrame")
card.place(relx=0.5, rely=0.5, anchor="center")

title_label = ttk.Label(card, text="فرم ثبت اطلاعات",style="TLabel")
title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15))

ttk.Label(card, text=":نام").grid(row=1, column=1, sticky="w", pady=6)
entry_name = tk.Entry(card, width=25)
entry_name.grid(row=1, column=0, pady=6)

ttk.Label(card, text=":نام خانوادگی").grid(row=2, column=1, sticky="w", pady=6)
entry_lastname = ttk.Entry(card, width=25)
entry_lastname.grid(row=2, column=0, pady=6)

ttk.Label(card, text="عنوان:").grid(row=3, column=1, sticky="w", pady=6)
combo_title = ttk.Combobox(
    card,
    values=["دکتر", "مهندس", "استاد"],
    state="readonly",
    width=22,
    style="TCombobox"
)
combo_title.grid(row=3, column=0, pady=6)

ttk.Label(card, text=":جنسیت").grid(row=4, column=1, sticky="w", pady=6)

gender_var = tk.IntVar()
gender_frame = ttk.Frame(card, style="Card.TFrame")
gender_frame.grid(row=4, column=0, sticky="e")

ttk.Radiobutton(gender_frame, text="خانم", variable=gender_var, value=1).pack(side="right", padx=5)
ttk.Radiobutton(gender_frame, text="آقا", variable=gender_var, value=0).pack(side="right", padx=5)

submit_btn = ttk.Button(card, text="ثبت اطلاعات", command=submit)
submit_btn.grid(row=5, column=0, columnspan=2, pady=15)

label_result = ttk.Label(card, text="", font=("Yekan Bakh", 11, "bold"))
label_result.grid(row=6, column=0, columnspan=2)


root.mainloop()

