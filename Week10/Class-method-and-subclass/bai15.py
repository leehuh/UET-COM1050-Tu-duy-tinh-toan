class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    def income(self) -> float:
        return self.salary

class Manager(Employee):
    def __init__(self, name: str, salary: float, bonus: float):
        super().__init__(name, salary)
        self.bonus = bonus

    def income(self) -> float:
        return self.salary + self.bonus

kind = input().strip()
parts = input().split()

if kind == "Manager":
    emp = Manager(parts[0], float(parts[1]), float(parts[2]))
else:
    emp = Employee(parts[0], float(parts[1]))

inc = emp.income()
print(int(inc) if inc.is_integer() else inc)