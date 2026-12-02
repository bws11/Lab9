class Rectangle:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
    
    def area(self) -> int:
        return self.width * self.height

    def perimeter(self) -> int:
        return self.width * 2 + self.height * 2

    def display_info(self) -> None:
        print(f"Height: {self.height}\nWidth: {self.width}\nArea: {self.area()}\nPerimeter: {self.perimeter()}")

my_rectangle = Rectangle(5, 3)
my_rectangle.display_info()