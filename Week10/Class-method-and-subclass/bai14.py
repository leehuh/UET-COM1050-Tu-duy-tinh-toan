class Animal:
    def speak(self) -> str:
        return ""

class Dog(Animal):
    def speak(self) -> str:
        return "Woof"

class Cat(Animal):
    def speak(self) -> str:
        return "Meow"

kind = input().strip()
obj = Dog() if kind == "Dog" else Cat()
print(obj.speak())