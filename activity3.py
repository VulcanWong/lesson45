class parrot:
    species = "birds"
    def __init__(self, name, age):
        self.name = name
        self.age = age
ob = parrot("blue", 10)
ob1 = parrot("wool", 15)

print("blue is a {}".format(ob.species))
print("wool is also a {}".format(ob1.species))

print("{} is {} years old".format(ob.name, ob.age))
print("{} is {} years old".format(ob1.name, ob1.age))
