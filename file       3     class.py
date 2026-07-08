class Rectangle:
    def __init__(self , w , h):
        self.width = w
        self.height =h

    def __str__(self):
        return f'Rectangle({self.width}, {self.height})'

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

r1 = Rectangle(10 , 20)
r2 = Rectangle(5 , 8)
print(r1.area())
print(r2.perimeter())

print(r1)