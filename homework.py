class robot:
    def __init__(self, name, color, weight, height):
        self.name = name 
        self.color = color
        self.weight = weight
        self.height = height
    def introdunction(self):
        print("Hi, my name is", self.name)
        print("My favourite color is", self.color)
    def details(self):
        print("My weight is", self.weight, "kg")
        print("My height is", self.height, "cm")
ob = robot("1x1x1x1", "gold", 125, 155)
ob.introdunction()
print("i'm done introducing")
ob.details()
print("I have done introducing my self and I have also told you my details, bye bye!!!!:):)")