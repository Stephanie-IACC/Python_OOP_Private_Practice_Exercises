from .Base_Class import Shape


class Rectangle(Shape):
    def __init__(self, length, width):
        super().__init__(length, width)

    def area(self):
        area_of_rectangle = self._length * self._width
        return area_of_rectangle
    
    def perimeter(self):
        perimeter_of_rectangle = 2 * (self._length + self._width)
        return perimeter_of_rectangle