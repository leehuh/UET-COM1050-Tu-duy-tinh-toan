class Book:
    def __init__(self, title: str, author: str, year: int):
        self.title = title
        self.author = author
        self.year = year

class Library:
    def __init__(self):
        self.books = []

    def add(self, book: Book):
        self.books.append(book)

    def count_by_author(self, name: str) -> int:
        return sum(1 for b in self.books if b.author == name)

    def find_by_year(self, y: int) -> int:
        return sum(1 for b in self.books if b.year == y)

n = int(input())
lib = Library()

for _ in range(n):
    line = input().strip()
    cmd, data = line.split(" ", 1)
    if cmd == "ADD":
        title, author, year = [x.strip() for x in data.split(";")]
        lib.add(Book(title, author, int(year)))
    elif cmd == "COUNT":
        print(lib.count_by_author(data.strip()))
    elif cmd == "COUNTYEAR":
        print(lib.find_by_year(int(data.strip())))