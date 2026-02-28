class square:

    def __init__(self, side):
        self.side = side 

    def area(self):
        print("I am a square and my area is : ",self.side**2)

class circle:

    def __init__(self, radius):
        self.radius = radius 

    def area(self):
        print("I am a circle and my area is : ",3.14*self.radius*self.radius)

osquare = square (6)
ocircle = circle(6)

for shape in (osquare, ocircle):
    shape.area()
