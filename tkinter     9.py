from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

window = Tk()
window.title("نرم‌افزار مدیریت عروسک‌ها")
window.geometry("800x800")
window.resizable(False, False)
window.config(bg="SeaGreen1")

# اتصال به دیتابیس
conn = sqlite3.connect("fadak-rest.db")
cursor = conn.cursor()

# ایجاد جدول عروسک‌ها (اگر وجود نداشته باشد)
cursor.execute('''
CREATE TABLE IF NOT EXISTS Toys (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER,
    category TEXT,
    sales_count INTEGER DEFAULT 0,
    is_new BOOLEAN DEFAULT 0,
    is_favorite BOOLEAN DEFAULT 0
)
''')
conn.commit()


# ============= توابع مربوط به عروسک‌ها =============

def show_toys_window(title, query, params=()):
    """نمایش پنجره با لیست عروسک‌ها بر اساس کوئری"""
    toys_window = Toplevel(window)
    toys_window.title(title)
    toys_window.geometry("600x500")
    toys_window.config(bg="lightblue")

    # عنوان
    Label(toys_window, text=title, font=("B Titr", 16), bg="lightblue").pack(pady=10)

    # فریم برای لیست
    frame = Frame(toys_window, bg="lightblue")
    frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

    # اسکرول بار
    scrollbar = Scrollbar(frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    # لیست باکس
    listbox = Listbox(frame, font=("B Nazanin", 12), yscrollcommand=scrollbar.set, height=15)
    listbox.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.config(command=listbox.yview)

    # دریافت داده‌ها از دیتابیس
    cursor.execute(query, params)
    toys = cursor.fetchall()

    if toys:
        for toy in toys:
            # نمایش با فرمت: نام - قیمت - تعداد فروش
            display_text = f"{toy[1]} - قیمت: {toy[2]:,} تومان"
            if toy[3]:
                display_text += f" - {toy[3]}"
            if toy[4] > 0:
                display_text += f" - فروش: {toy[4]} عدد"
            listbox.insert(END, display_text)
    else:
        listbox.insert(END, "هیچ عروسکی یافت نشد!")

    # دکمه بستن
    Button(toys_window, text="بستن", command=toys_window.destroy,
           bg="red", fg="white", font=("B Nazanin", 12)).pack(pady=10)


def show_best_selling_toys():
    """نمایش عروسک‌های پرفروش"""
    query = "SELECT * FROM Toys WHERE sales_count > 0 ORDER BY sales_count DESC LIMIT 10"
    show_toys_window("عروسک‌های پرفروش", query)


def show_new_toys():
    """نمایش عروسک‌های جدید"""
    query = "SELECT * FROM Toys WHERE is_new = 1 ORDER BY id DESC"
    show_toys_window("عروسک‌های جدید", query)


def show_favorite_toys():
    """نمایش عروسک‌های مورد علاقه"""
    query = "SELECT * FROM Toys WHERE is_favorite = 1 ORDER BY name"
    show_toys_window("عروسک‌های مورد علاقه", query)


def add_sample_toys():
    """افزودن عروسک‌های نمونه برای تست"""
    sample_toys = [
        ("باربی صورتی", 250000, "باربی", 15, 1, 1),
        ("عروسک خرسی", 180000, "خرس", 8, 0, 1),
        ("اسپایدرمن", 320000, "اکشن", 22, 1, 0),
        ("الزا", 280000, "دیزنی", 5, 0, 1),
        ("بتمن", 350000, "اکشن", 12, 1, 0),
        ("پلنگ صورتی", 200000, "کارتونی", 3, 0, 0),
        ("میکی ماوس", 220000, "دیزنی", 7, 1, 1),
        ("عروسک پارچه‌ای", 150000, "پارچه‌ای", 0, 0, 0),
    ]

    for toy in sample_toys:
        cursor.execute('''
        INSERT INTO Toys (name, price, category, sales_count, is_new, is_favorite)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', toy)
    conn.commit()
    messagebox.showinfo("موفق", "عروسک‌های نمونه با موفقیت اضافه شدند!")


# ============= بخش منوها =============

# منوی اصلی
menubar = Menu(window)
window.configure(menu=menubar)

# منوی کاربر
user_menu = Menu(menubar, tearoff=0)
user_menu.add_command(label="افزودن کاربر جدید")
user_menu.add_command(label="ویرایش کاربر")
user_menu.add_command(label="حذف کاربر")
menubar.add_cascade(label="کاربر", menu=user_menu)

# منوی عروسک (با دکمه‌های مورد نظر)
toys_menu = Menu(menubar, tearoff=0)
toys_menu.add_command(label="عروسک‌های پرفروش", command=show_best_selling_toys)
toys_menu.add_separator()  # خط جداکننده
toys_menu.add_command(label="مشاهده عروسک‌های جدید", command=show_new_toys)
toys_menu.add_sep
arator()
toys_menu.add_command(label="عروسک‌های مورد علاقه", command=show_favorite_toys)
toys_menu.add_separator()
toys_menu.add_command(label="افزودن عروسک نمونه (تست)", command=add_sample_toys)
menubar.add_cascade(label="عروسک", menu=toys_menu)

# منوی خروج
exit_menu = Menu(menubar, tearoff=0)
exit_menu.add_command(label="خروج", command=window.quit)
menubar.add_cascade(label="خروج", menu=exit_menu)

# ============= بخش اصلی صفحه =============

# تصویر پس‌زمینه
try:
    bg_image = PhotoImage(file="back.png")
    bg_label = Label(window, image=bg_image)
    bg_label.pack(fill=BOTH, expand=True)
except:
    # اگر تصویر موجود نبود، یک متن نمایش داده می‌شود
    Label(window, text="به نرم‌افزار مدیریت عروسک‌ها خوش آمدید",
          font=("B Titr", 20), bg="SeaGreen1", fg="white").pack(expand=True)

# ============= اجرای برنامه =============
window.mainloop()

# بستن اتصال دیتابیس
conn.close()