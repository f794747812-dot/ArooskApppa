from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

window = Tk()
window.title("تحلیل ترند عروسک‌ها ۱۴۰۳-۱۴۰۵")
window.geometry("850x600")
window.config(bg="SeaGreen1")

conn = sqlite3.connect("fadak-rest.db")
cursor = conn.cursor()

# ============= ایجاد جدول =============
cursor.execute('''
CREATE TABLE IF NOT EXISTS TrendToys (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    toy_type TEXT,
    color TEXT,
    sales_count INTEGER,
    popularity_score INTEGER
)
''')
conn.commit()


# ============= داده‌های ترند ۱۴۰۳ تا ۱۴۰۵ =============
def add_trend_data():
    cursor.execute("DELETE FROM TrendToys")

    # داده‌های ترند فقط ۱۴۰۳ تا ۱۴۰۵
    trend_data = [
        # سال ۱۴۰۳
        (1403, "دخترک برفی", "سفید", 620, 96),
        (1403, "پری دریایی", "سبز-آبی", 580, 92),
        (1403, "باب اسفنجی", "زرد", 510, 85),
        (1403, "دایناسور", "سبز", 490, 83),
        (1403, "آنا", "بنفش", 470, 80),

        # سال ۱۴۰۴
        (1404, "یونیکورن", "بنفش-طلایی", 700, 98),
        (1404, "دایناسور", "سبز", 650, 94),
        (1404, "رنگین‌کمان", "چند رنگ", 590, 90),
        (1404, "پری دریایی", "سبز-آبی", 560, 87),
        (1404, "الماس", "آبی-نقره‌ای", 530, 85),

        # سال ۱۴۰۵
        (1405, "رباتیک", "نقره‌ای", 780, 99),
        (1405, "فضایی", "آبی-نقره‌ای", 720, 97),
        (1405, "هولوگرافیک", "بنفش", 680, 95),
        (1405, "یونیکورن", "طلایی", 650, 93),
        (1405, "LED", "چند رنگ", 620, 91)
    ]

    for data in trend_data:
        cursor.execute('''
        INSERT INTO TrendToys (year, toy_type, color, sales_count, popularity_score)
        VALUES (?, ?, ?, ?, ?)
        ''', data)

    conn.commit()
    messagebox.showinfo("موفق", f"داده‌های ترند {len(trend_data)} عروسک برای سال‌های ۱۴۰۳ تا ۱۴۰۵ اضافه شد!")


# ============= نمایش تحلیل =============
def show_trend_analysis():
    analysis_window = Toplevel(window)
    analysis_window.title("تحلیل ترند ۱۴۰۳-۱۴۰۵")
    analysis_window.geometry("850x650")
    analysis_window.config(bg="lightblue")

    Label(analysis_window, text="📊 تحلیل ترند عروسک‌ها (۱۴۰۳-۱۴۰۵)",
          font=("B Titr", 18), bg="lightblue").pack(pady=10)

    # ===== جدول اصلی =====
    frame_table = Frame(analysis_window, bg="lightblue")
    frame_table.pack(fill=BOTH, expand=True, padx=10, pady=10)

    tree = ttk.Treeview(frame_table, columns=("سال", "نوع عروسک", "رنگ", "فروش", "امتیاز"),
                        show="headings", height=8)
    tree.heading("سال", text="سال")
    tree.heading("نوع عروسک", text="نوع عروسک")
    tree.heading("رنگ", text="رنگ")
    tree.heading("فروش", text="تعداد فروش")
    tree.heading("امتیاز", text="امتیاز")

    tree.column("سال", width=80)
    tree.column("نوع عروسک", width=150)
    tree.column("رنگ", width=140)
    tree.column("فروش", width=120)
    tree.column("امتیاز", width=100)

    scroll = ttk.Scrollbar(frame_table, orient=VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)

    tree.pack(side=LEFT, fill=BOTH, expand=True)
    scroll.pack(side=RIGHT, fill=Y)

    # دریافت داده‌ها
    cursor.execute("SELECT * FROM TrendToys WHERE year >= 1403 ORDER BY year, sales_count DESC")
    trends = cursor.fetchall()

    for trend in trends:
        tree.insert("", END, values=(trend[1], trend[2], trend[3], trend[4], trend[5]))

    # ===== تحلیل سالانه =====
    frame_yearly = Frame(analysis_window, bg="lightyellow", relief=RAISED, bd=2)
    frame_yearly.pack(fill=X, padx=10, pady=5)

    Label(frame_yearly, text=" تحلیل سالانه:",
          font=("B Nazanin", 14, "bold"), bg="lightyellow").pack(pady=5)

    for year in [1403, 1404, 1405]:
        cursor.execute('''
        SELECT toy_type, color, MAX(sales_count) 
        FROM TrendToys 
        WHERE year = ?
        ''', (year,))
        top = cursor.fetchone()

        cursor.execute('''
        SELECT color, COUNT(*) as count 
        FROM TrendToys 
        WHERE year = ?
        GROUP BY color 
        ORDER BY count DESC 
        LIMIT 3
        ''', (year,))
        colors = cursor.fetchall()

        color_text = ", ".join([f"{c[0]}" for c in colors])

        Label(frame_yearly, text=f"سال {year}:",
              font=("B Nazanin", 12, "bold"), bg="lightyellow").pack()
        Label(frame_yearly, text=f"  🏆 پرفروش‌ترین: {top[0]} ({top[1]}) - {top[2]} عدد",
              font=("B Nazanin", 11), bg="lightyellow").pack()
        Label(frame_yearly, text=f"  🎨 رنگ‌های برتر: {color_text}",
              font=("B Nazanin", 11), bg="lightyellow").pack()
        Label(frame_yearly, text="-"*50, bg="lightyellow").pack()

    # ===== تحلیل رنگ‌ها =====
    frame_colors = Frame(analysis_window, bg="lightgreen", relief=RAISED, bd=2)
    frame_colors.pack(fill=X, padx=10, pady=5)

    Label(frame_colors, text="🎨 رنگ‌های پرطرفدار (۳ سال اخیر):",
          font=("B Nazanin", 14, "bold"), bg="lightgreen").pack(pady=5)

    cursor.execute('''
    SELECT color, SUM(sales_count) as total_sales, COUNT(*) as count
    FROM TrendToys
    WHERE year >= 1403
    GROUP BY color
    ORDER BY total_sales DESC
    LIMIT 5
    ''')
    top_colors = cursor.fetchall()

    for i, color in enumerate(top_colors, 1):
        emoji = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"][i-1]
        Label(frame_colors, text=f"{emoji} {color[0]}: {color[1]} فروش در {color[2]} عروسک",
              font=("B Nazanin", 11), bg="lightgreen").pack()

    # ===== نتیجه‌گیری نهایی =====
    frame_result = Frame(analysis_window, bg="lightpink", relief=RAISED, bd=2)
    frame_result.pack(fill=X, padx=10, pady=5)

    # پرفروش‌ترین کلی
    cursor.execute('''
    SELECT toy_type, color, year, MAX(sales_count)
    FROM TrendToys
    WHERE year >= 1403
    ''')
    overall_top = cursor.fetchone()

    # روند فروش
    cursor.execute('''
    SELECT year, AVG(sales_count) as avg_sales
    FROM TrendToys
    WHERE year >= 1403
    GROUP BY year
    ORDER BY year
    ''')
    yearly_avg = cursor.fetchall()

    result_text = " **نتیجه‌گیری نهایی:**\n\n"
    result_text += f"🔹 پرفروش‌ترین عروسک: **{overall_top[0]}** با رنگ **{overall_top[1]}** ({overall_top[3]} عدد در سال {overall_top[2]})\n\n"
    result_text += "🔹 روند فروش:\n"
    for avg in yearly_avg:
        result_text += f"   • سال {avg[0]}: میانگین {avg[1]:.0f} فروش\n"

    cursor.execute('''
    SELECT 
        CASE 
            WHEN sales_count > 650 THEN '🔴 فوق‌العاده'
            WHEN sales_count > 550 THEN '🟡 عالی'
            WHEN sales_count > 450 THEN '🟢 خوب'
            ELSE '🔵 متوسط'
        END as level,
        COUNT(*) as count
    FROM TrendToys
    WHERE year >= 1403
    GROUP BY level
    ''')
    levels = cursor.fetchall()

    result_text += "\n🔹 سطح فروش:\n"
    for level in levels:
        result_text += f"   • {level[0]}: {level[1]} عروسک\n"

    Label(frame_result, text=result_text, font=("B Nazanin", 12),
          bg="lightpink", justify=RIGHT).pack(pady=10)

    # دکمه بستن
    Button(analysis_window, text="بستن", command=analysis_window.destroy,
           font=("B Nazanin", 12), bg="red", fg="white").pack(pady=5)

# ============= منو =============
menubar = Menu(window)
window.configure(menu=menubar)

trend_menu = Menu(menubar, tearoff=0)
trend_menu.add_command(label="➕ افزودن داده‌های ترند (۱۴۰۳-۱۴۰۵)", command=add_trend_data)
trend_menu.add_separator()
trend_menu.add_command(label="نمایش تحلیل ترند", command=show_trend_analysis)
trend_menu.add_separator()
trend_menu.add_command(label=" خروج", command=window.quit)

menubar.add_cascade(label=" ترند عروسک‌ها", menu=trend_menu)

# ============= صفحه اصلی =============
Label(window, text=" تحلیل ترند عروسک‌ها",
      font=("B Titr", 26), bg="SeaGreen1", fg="white").pack(expand=True, pady=30)

Label(window, text="۱۴۰۳ تا ۱۴۰۵",
      font=("B Titr", 20), bg="SeaGreen1", fg="gold").pack()

Label(window, text="از منوی بالا گزینه 'نمایش تحلیل ترند' را انتخاب کنید",
      font=("B Nazanin", 14), bg="SeaGreen1", fg="yellow").pack(pady=20)

window.mainloop()
conn.close()