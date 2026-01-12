class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def bark(self):
        print(f"{self.name} says:i will give milk !")
my_dog=Dog("anu",3)
your_dog=Dog("anu",20)
print(my_dog.name)
print(my_dog.age)
my_dog.bark()
my_dog.age=4
print(my_dog.age)
