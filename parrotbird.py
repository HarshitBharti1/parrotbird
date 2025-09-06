class Parrot:
    species = "Bird"

    def __init__(self, name, age):
        self.name = name
        self.age = age

blu = Parrot("Blu", 13)
woo = Parrot("Woo", 14)

print("Blu is a {}".format(blu.species))
print("Woo is a {}".format(woo.species))

print("{} is {} years old".format(blu.name, blu.age))
print("{} is {} years old".format(woo.name, woo.age))