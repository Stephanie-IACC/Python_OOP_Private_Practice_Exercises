from .Base_Class import Shape

class Check(Shape):
    @property
    def is_square(self):
        return self._length == self._width
    
    def shape_description(self):
        if self.is_square:
            return "The shape has equal sides therefore it is a square"
        else:
            return "The shape does not have equal sides therefore it is a rectangle"
