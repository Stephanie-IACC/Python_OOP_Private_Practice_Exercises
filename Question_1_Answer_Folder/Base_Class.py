from abc import ABC, abstractmethod
class Shape:
    def __init__(self, length, width):
        self._length = length
        self._width = width
    
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass







    

