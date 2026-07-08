from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
import os

window = Tk()
window.title("Software Project")
window.geometry("800x800")
window.resizable(False, False)
window.config(bg="SeaGreen1")

conn = sqlite3.connect("fadak-rest.db")
cursor = conn.cursor()


def create_user():
    user_window = Toplevel(window)
    user_window.title("افزودن کاربر جدید")
    user_window.geometry("400x300")
    user_window.config(bg="gray")
    user_window.resizable(False, False)

    Label(user_window, text="نام:", font=("Arial", 12), bg="gray").pack(pady=10)
    entry_name = Entry(user_window, font=("Arial", 12), width=25)
    entry_name.pack(pady=5)

    Label(user_window, text="شماره تماس:", font=("Arial", 12), bg="gray").pack(pady=10)
    entry_phone = Entry(user_window, font=("Arial", 12), width=25)
    entry_phone.pack(pady=5)

    def save():
        nameE = entry_name.get()
        phoneE = entry_phone.get()
        if nameE and phoneE:
            cursor.execute("INSERT INTO Users (name, phone) VALUES (?,?)", (nameE, phoneE))
            conn.commit()
            messagebox.showinfo("موفق", "کاربر با موفقیت اضافه شد")
            user_window.destroy()
        else:
            messagebox.showwarning("خطا", "لطفا همه فیلدها را پر کنید")

    Button(user_window, text="ذخیره", command=save, font=("Arial", 12), bg="green", fg="white").pack(pady=20)


def delete_user():
    def removeDb():
        phoneE = entry_user_phone.get()
        if phoneE:
            cursor.execute("DELETE from Users WHERE phone=?", (phoneE,))
            conn.commit()
            if cursor.rowcount == 0:
                messagebox.showwarning("خطا", "کاربری با این شماره تلفن یافت نشد")
            else:
                messagebox.showinfo("موفق", "کاربر با موفقیت حذف شد")
                delete_user_window.place_forget()

    delete_user_window = Frame(window, bg="yellow", width=400, height=200)
    delete_user_window.pack_propagate(False)
    delete_user_window.place(x=200, y=200)

    Label(delete_user_window, text="شماره تلفن کاربر:", font=("Arial", 12)).pack(pady=10)
    entry_user_phone = Entry(delete_user_window, font=("Arial", 12), width=25)
    entry_user_phone.pack(pady=5)

    Button(delete_user_window, text="حذف", command=removeDb, bg="red", fg="white").pack(pady=10)

    def cancel():
        delete_user_window.place_forget()

    Button(delete_user_window, text="پشیمان شدم", command=cancel).pack(pady=10)


# ============= راه حل نمایش تصویر =============

# روش ۱: اگر فایل تصویر در مسیر درست وجود داره
try:
    # بررسی وجود فایل
    if os.path.exists("back.png"):
        bg_image = PhotoImage(file="back.png")
        bg_label = Label(window, image=bg_image)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        bg_label.image = bg_image  # مهم: برای جلوگیری از حذف توسط گاربیج کالکتر
    else:
        # اگر فایل وجود نداره، یک پس‌زمینه رنگی با متن نمایش بده
        Label(window, text=" نرم‌افزار مدیریت",
              font=("B Titr", 24), bg="SeaGreen1", fg="white").place(relx=0.5, rely=0.3, anchor="center")
        Label(window, text="تصویر back.png یافت نشد!",
              font=("B Nazanin", 14), bg="SeaGreen1", fg="yellow").place(relx=0.5, rely=0.4, anchor="center")
except Exception as e:
    print(f"خطا در بارگذاری تصویر: {e}")
    Label(window, text="خطا در بارگذاری تصویر",
          font=("B Nazanin", 14), bg="SeaGreen1", fg="red").place(relx=0.5, rely=0.5, anchor="center")

# ============= منوها =============
menubar = Menu(window)
window.configure(menu=menubar)

user_menu = Menu(menubar, tearoff=0)
user_menu.add_command(label="افزودن کاربر جدید", command=create_user)
user_menu.add_command(label="ویرایش کاربر")
user_menu.add_command(label="حذف کاربر", command=delete_user)
menubar.add_cascade(label="کاربر", menu=user_menu)

food_menu = Menu(menubar, tearoff=0)
food_menu.add_command(label="افزودن عروسک جدید")
food_menu.add_command(label="ویرایش عروسک")
food_menu.add_command(label="حذف عروسک")
menubar.add_cascade(label="عروسک", menu=food_menu)

window.mainloop()