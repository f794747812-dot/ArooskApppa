
# لیست عروسک‌ها با موجودی
products = [
    {"name": "خرس عروسکی قهوه‌ای", "stock": 15},
    {"name": "عروسک باربی صورتی", "stock": 0},
    {"name": "پنگوئن نرم", "stock": 8},
    {"name": "گربه مخمل‌دار", "stock": 0},
    {"name": "خرگوش سفید", "stock": 3},
    {"name": "فیل آبی", "stock": 0},
    {"name": "میمون قهوه‌ای", "stock": 12}
]

# لیست‌های جداگانه
available = []  # موجود
unavailable = []  # ناموجود

# دسته‌بندی عروسک‌ها
for product in products:
    if product["stock"] > 0:
        available.append(product)
    else:
        unavailable.append(product)

# نمایش عروسک‌های موجود
print("=== عروسک‌های موجود ===")
if len(available) > 0:
    for item in available:
        print(f"✓ {item['name']} - تعداد: {item['stock']} عدد")
else:
    print("هیچ عروسکی موجود نیست")

# نمایش عروسک‌های ناموجود
print("\n=== عروسک‌های ناموجود ===")
if len(unavailable) > 0:
    for item in unavailable:
        print(f"✗ {item['name']} - موجودی: {item['stock']} عدد")
else:
    print("همه عروسک‌ها موجود هستند")

# آمار کلی
print(f"\n--- آمار ---")
print(f"تعداد کل عروسک‌ها: {len(products)}")
print(f"عروسک‌های موجود: {len(available)}")
print(f"عروسک‌های ناموجود: {len(unavailable)}")