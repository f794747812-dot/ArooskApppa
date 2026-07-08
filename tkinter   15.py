class Discount:
    def calculate_discount(price, is_member):
        if price < 0:
            raise ValueError("Price cannot be negative")

        discount = 0
        if is_member:
            discount = 0.1
        if price > 1000:
            discount += 0.05

        return price * (1 - discount)

