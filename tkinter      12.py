from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

window = Tk()
window.title("مقایسه محبوبیت عروسک‌ها")
window.geometry("700x600")
window.config(bg="SeaGreen1")

conn = sqlite3.connect("fadak-rest.db")
cursor = conn.cursor()

# ============= ایجاد جدول =============
cursor.execute('''
CREATE TABLE IF NOT EXISTS ToyFans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    toy_name TEXT,
    fan_count INTEGER,
    age_group TEXT,
    gender TEXT
)
''')
conn.commit()


# ============= داده‌های نمونه =============
def add_data():
    cursor.execute("DELETE FROM ToyFans")

    # داده‌های طرفداران
    fans = [
        ("عروسک بافتنی", 320, "کودک", "دختر"),
        ("عروسک بافتنی", 180, "کودک", "پسر"),
        ("عروسک بافتنی", 450, "نوجوان", "دختر"),
        ("عروسک بافتنی", 200, "نوجوان", "پسر"),
        ("عروسک بافتنی", 280, "بزرگسال", "زن"),
        ("عروسک بافتنی", 120, "بزرگسال", "مرد"),

        ("باربی", 580, "کودک", "دختر"),
        ("باربی", 120, "کودک", "پسر"),
        ("باربی", 720, "نوجوان", "دختر"),
        ("باربی", 180, "نوجوان", "پسر"),
        ("باربی", 350, "بزرگسال", "زن"),
        ("باربی", 80, "بزرگسال", "مرد"),

        ("خرس", 420, "کودک", "دختر"),
        ("خرس", 380, "کودک", "پسر"),
        ("خرس", 310, "نوجوان", "دختر"),
        ("خرس", 290, "نوجوان", "پسر"),
        ("خرس", 200, "بزرگسال", "زن"),
        ("خرس", 160, "بزرگسال", "مرد")
    ]

    for fan in fans:
        cursor.execute('''
        INSERT INTO ToyFans (toy_name, fan_count, age_group, gender)
        VALUES (?, ?, ?, ?)
        ''', fan)

    conn.commit()
    messagebox.showinfo("موفق", "داده‌های طرفداران اضافه شد!")


# ============= نمایش نتیجه =============
def show_result():
    result_window = Toplevel(window)
    result_window.title("نتیجه مقایسه محبوبیت")
    result_window.geometry("750x600")
    result_window.config(bg="lightyellow")

    Label(result_window, text=" مقایسه محبوبیت عروسک‌ها",
          font=("B Titr", 18), bg="lightyellow").pack(pady=10)

    # ===== بخش اول: آمار کلی =====
    frame_stats = Frame(result_window, bg="lightblue", relief=RAISED, bd=2)
    frame_stats.pack(fill=X, padx=20, pady=10)

    Label(frame_stats, text=" آمار کلی طرفداران:",
          font=("B Nazanin", 14, "bold"), bg="lightblue").pack(pady=5)

    # محاسبه مجموع طرفداران هر عروسک
    toys = ["عروسک بافتنی", "باربی", "خرس"]
    totals = {}

    for toy in toys:
        cursor.execute("SELECT SUM(fan_count) FROM ToyFans WHERE toy_name=?", (toy,))
        totals[toy] = cursor.fetchone()[0] or 0

    # نمایش میله‌ای ساده
    max_fans = max(totals.values()) if totals.values() else 1

    for toy in toys:
        count = totals[toy]
        percent = (count / max_fans) * 100 if max_fans > 0 else 0
        bar_length = int(percent / 2)  # برای نمایش گرافیکی

        # انتخاب ایموجی
        if toy == "عروسک بافتنی":
            emoji = "🧶"
            color = "orange"
        elif toy == "باربی":
            emoji = "👸"
            color = "pink"
        else:
            emoji = "🐻"
            color = "brown"

        Label(frame_stats, text=f"{emoji} {toy}: {count} نفر",
              font=("B Nazanin", 12), bg="lightblue").pack()

        # نوار پیشرفت ساده
        bar_frame = Frame(frame_stats, bg="lightblue")
        bar_frame.pack(fill=X, padx=20, pady=2)

        bar = Label(bar_frame, text="█" * bar_length, bg=color, fg=color)
        bar.pack(side=LEFT)

        Label(bar_frame, text=f" {percent:.1f}%", font=("B Nazanin", 10), bg="lightblue").pack(side=LEFT)

    # ===== بخش دوم: برنده =====
    winner = max(totals, key=totals.get)
    winner_count = totals[winner]

    frame_winner = Frame(result_window, bg="gold", relief=RAISED, bd=3)
    frame_winner.pack(fill=X, padx=20, pady=10)

    winner_emoji = {"عروسک بافتنی": "🧶", "باربی": "👸", "خرس": "🐻"}[winner]

    Label(frame_winner, text=f"🏆 {winner_emoji} عروسک {winner} با {winner_count} نفر طرفدار برنده شد!",
          font=("B Nazanin", 16, "bold"), bg="gold", fg="darkred").pack(pady=10)

    # ===== بخش سوم: تفکیک سنی =====
    frame_age = Frame(result_window, bg="lightgreen", relief=RAISED, bd=2)
    frame_age.pack(fill=X, padx=20, pady=10)

    Label(frame_age, text="👥 تفکیک سنی طرفداران:",
          font=("B Nazanin", 14, "bold"), bg="lightgreen").pack(pady=5)

    for toy in toys:
        Label(frame_age, text=f"📌 {toy}:",
              font=("B Nazanin", 12, "bold"), bg="lightgreen").pack()

        cursor.execute('''
        SELECT age_group, SUM(fan_count) 
        FROM ToyFans 
        WHERE toy_name=? 
        GROUP BY age_group
        ORDER BY age_group
        ''', (toy,))

        age_data = cursor.fetchall()
        for age in age_data:
            Label(frame_age, text=f"   • {age[0]}: {age[1]} نفر",
                  font=("B Nazanin", 11), bg="lightgreen").pack()

    # ===== بخش چهارم: تفکیک جنسیتی =====
    frame_gender = Frame(result_window, bg="lightpink", relief=RAISED, bd=2)
    frame_gender.pack(fill=X, padx=20, pady=10)

    Label(frame_gender, text="👫 تفکیک جنسیتی طرفداران:",
          font=("B Nazanin", 14, "bold"), bg="lightpink").pack(pady=5)

    for toy in toys:
        cursor.execute('''
        SELECT gender, SUM(fan_count) 
        FROM ToyFans 
        WHERE toy_name=? 
        GROUP BY gender
        ''', (toy,))

        gender_data = cursor.fetchall()
        gender_text = ""
        for g in gender_data:
            gender_text += f"{g[0]}: {g[1]} نفر  "

        Label(frame_gender, text=f"• {toy}: {gender_text}",
              font=("B Nazanin", 11), bg="lightpink").pack()

    # ===== دکمه بستن =====
    Button(result_window, text="بستن", command=result_window.destroy,
           font=("B Nazanin", 12), bg="red", fg="white").pack(pady=10)

# ============= منو =============
menubar = Menu(window)
window.configure(menu=menubar)

toy_menu = Menu(menubar, tearoff=0)
toy_menu.add_command(label="➕ افزودن داده‌های نمونه", command=add_data)
toy_menu.add_separator()
toy_menu.add_command(label="📊 نمایش نتیجه مقایسه", command=show_result)
toy_menu.add_separator()
toy_menu.add_command(label=" خروج", command=window.quit)

menubar.add_cascade(label=" مقایسه عروسک‌ها", menu=toy_menu)

# ============= صفحه اصلی =============
Label(window, text=" مقایسه محبوبیت عروسک‌ها",
      font=("B Titr", 24), bg="SeaGreen1", fg="white").pack(expand=True, pady=30)

Label(window, text="🧶 عروسک بافتنی  👸 باربی  🐻 خرس",
      font=("B Nazanin", 18), bg="SeaGreen1", fg="gold").pack()

Label(window, text="از منوی بالا گزینه 'نمایش نتیجه مقایسه' را انتخاب کنید",
      font=("B Nazanin", 14), bg="SeaGreen1", fg="yellow").pack(pady=20)

window.mainloop()
conn.close()