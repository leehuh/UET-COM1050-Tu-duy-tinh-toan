class Person:
    def __init__(self, name: str, age: str):
        self.name = name
        self.age = age

    def describe(self) -> str:
        return f"{self.name} {self.age}"

class Student(Person):
    def __init__(self, name: str, age: str, school: str):
        super().__init__(name, age)
        self.school = school

    def describe(self) -> str:
        return f"{self.name} {self.age} {self.school}"

kind = input().strip()
parts = input().split()

obj = Student(parts[0], parts[1], parts[2]) if kind == "Student" else Person(parts[0], parts[1])
print(obj.describe())