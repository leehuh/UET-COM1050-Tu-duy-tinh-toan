class Printer:
    def print_value(self, x: int):
        print(x)

class BinaryPrinter(Printer):
    def print_value(self, x: int):
        print(bin(x)[2:])

n = int(input())
BinaryPrinter().print_value(n)