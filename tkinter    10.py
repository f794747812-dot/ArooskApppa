from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

window = Tk()
window.title("تحلیل عروسک‌ها")
window.geometry("800x600")
window.config(bg="SeaGreen1")

conn = sqlite3.connect("fadak-rest.db")
cursor = conn.cursor()

# ایجاد جداول
cursor.execute('''
CREATE TABLE IF NOT EXISTS Toys (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    gender_preference TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    toy_id INTEGER,
    customer_gender TEXT
)
''')
conn.commit()


# افزودن داده‌های نمونه
def add_data():
    cursor.execute("DELETE FROM Toys")
    cursor.execute("DELETE FROM Orders")

    toys = [("باربی", "female"), ("اسپایدرمن", "male"), ("خرسی", "both"),
            ("الزا", "female"), ("بتمن", "male"), ("میکی", "both")]

    for toy in toys:
        cursor.execute("INSERT INTO Toys (name, gender_preference) VALUES (?,?)", toy)

    orders = [(1, "female"), (1, "female"), (2, "male"), (2, "male"),
              (3, "female"), (3, "male"), (4, "female"), (5, "male")]

    for order in orders:
        cursor.execute("INSERT INTO Orders (toy_id, customer_gender) VALUES (?,?)", order)

    conn.commit()
    messagebox.showinfo("موفق", "داده‌ها اضافه شد")


# نمایش نتیجه
def show_result():
    result_window = Toplevel(window)
    result_window.title("نتیجه تحلیل")
    result_window.geometry("500x400")
    result_window.config(bg="lightyellow")

    Label(result_window, text=" نتیجه تحلیل علاقمندان به عروسک‌ها",
          font=("B Titr", 14), bg="lightyellow").pack(pady=10)

    # آمار کلی
    cursor.execute("SELECT COUNT(*) FROM Orders WHERE customer_gender='male'")
    male = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Orders WHERE customer_gender='female'")
    female = cursor.fetchone()[0]

    total = male + female
    male_p = (male / total) * 100 if total > 0 else 0
    female_p = (female / total) * 100 if total > 0 else 0

    # نمایش آمار
    Label(result_window, text=f" مردان: {male} نفر ({male_p:.1f}%)",
          font=("B Nazanin", 14), fg="blue", bg="lightyellow").pack(pady=5)
    Label(result_window, text=f"{female} نفر ({female_p:.1f}%)",
          font=("B Nazanin", 14), fg="red", bg="lightyellow").pack(pady=5)

    # نتیجه نهایی
    if male > female:
        result = " مردان بیشتر به عروسک‌ها علاقه دارند!"
    elif female > male:
        result = " زنان بیشتر به عروسک‌ها علاقه دارند!"
    else:
        result = " علاقه مردان و زنان برابر است!"

    Label(result_window, text="-" * 40, bg="lightyellow").pack(pady=10)
    Label(result_window, text=result, font=("B Nazanin", 16, "bold"),
          fg="purple", bg="lightyellow").pack(pady=20)

    # نمایش هر عروسک با جنسیت غالب
    Label(result_window, text=" تفکیک هر عروسک:",
          font=("B Nazanin", 12), bg="lightyellow").pack(pady=5)

    cursor.execute('''
    SELECT name, gender_preference FROM Toys
    ''')

    for toy in cursor.fetchall():
        if toy[1] == "male":
            txt = f"{toy[0]} - مخصوص پسران"
        elif toy[1] == "female":
            txt = f"{toy[0]} - مخصوص دختران"
        else:
            txt = f"👫 {toy[0]} - مناسب هر دو"

        Label(result_window, text=txt, font=("B Nazanin", 12),
              bg="lightyellow").pack()


# ============= منو =============
menubar = Menu(window)
window.configure(menu=menubar)

toys_menu = Menu(menubar, tearoff=0)
toys_menu.add_command(label="افزودن داده‌های نمونه", command=add_data)
toys_menu.add_separator()
toys_menu.add_command(label=" نمایش نتیجه تحلیل", command=show_result)
toys_menu.add_separator()
toys_menu.add_command(label="خروج", command=window.quit)

menubar.add_cascade(label=" عروسک‌ها", menu=toys_menu)

# ============= صفحه اصلی =============
Label(window, text=" نرم‌افزار تحلیل عروسک‌ها",
      font=("B Titr", 20), bg="SeaGreen1", fg="white").pack(expand=True)

Label(window, text="از منوی بالا گزینه 'نمایش نتیجه تحلیل' را انتخاب کنید",
      font=("B Nazanin", 14), bg="SeaGreen1", fg="yellow").pack()

window.mainloop()
conn.close()