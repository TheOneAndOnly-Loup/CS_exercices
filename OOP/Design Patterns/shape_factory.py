from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, l, h):
        self.l = l
        self.h = h

    def calculate_area(self):
        return self.l * self.h

class Triangle(Shape):
    def __init__(self, l, h):
        self.l = l
        self.h = h

    def calculate_area(self):
        return self.l * self.h / 2
    
class ShapeFactory:
    @staticmethod
    def create_shape(shape_type: str, dimensions):
        if shape_type == "circle":
            return Circle(dimensions).calculate_area()
        
        elif shape_type == "rectangle":
            return Rectangle(dimensions[0], dimensions[1]).calculate_area()
        
        elif shape_type == "triangle":
            return Triangle(dimensions[0], dimensions[1]).calculate_area()

circle1 = ShapeFactory().create_shape("circle", 5)
rectangle1 = ShapeFactory().create_shape("rectangle", [2, 5])
triangle1 = ShapeFactory().create_shape("triangle", [2, 5])

print(circle1, rectangle1, triangle1)