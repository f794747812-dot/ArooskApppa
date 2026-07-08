# file 13.py - مدیریت اطلاعات فروش عروسک

# اطلاعات مشتری
customer_name = "فاطمه علیزاده"
customer_phone = "09123456789"
customer_city = "کاشان"

# اطلاعات فروشنده
seller_name = "علی رضایی"
seller_shop = "فروشگاه عروسک‌های ناز"
seller_phone = "09219876543"

# اطلاعات محصول عروسک
product_name = "خرس عروسکی قهوه‌ای"
product_price = 250000  # تومان
product_stock = 15  # تعداد موجودی

# نمایش اطلاعات
print("=== مشخصات مشتری ===")
print(f"نام: {customer_name}")
print(f"تلفن: {customer_phone}")
print(f"شهر: {customer_city}")

print("\n=== مشخصات فروشنده ===")
print(f"نام: {seller_name}")
print(f"فروشگاه: {seller_shop}")
print(f"تلفن: {seller_phone}")

print("\n=== مشخصات محصول ===")
print(f"نام محصول: {product_name}")
print(f"قیمت: {product_price:,} تومان")
print(f"موجودی: {product_stock} عدد")

# محاسبه قیمت با تخفیف
def calculate_discount(price, discount_percent):
    return price - (price * discount_percent / 100)

# اعمال تخفیف ۱۰٪
final_price = calculate_discount(product_price, 10)
print(f"\nقیمت با تخفیف ۱۰٪: {final_price:,.0f} تومان")