class Student:
    def __init__(self, name: str):
        self.name = name
        self.scores = []

    def add_score(self, subject: str, score: float):
        self.scores.append((subject, score))

    def avg(self) -> float:
        return sum(s for _, s in self.scores) / len(self.scores) if self.scores else 0.0

    def rank(self) -> str:
        a = self.avg()
        if a >= 8:
            return "Excellent"
        if a >= 6.5:
            return "Good"
        if a >= 5:
            return "Average"
        return "Poor"

name = input().strip()
n = int(input())
st = Student(name)

for _ in range(n):
    subj, score = input().split()
    st.add_score(subj, float(score))

print(f"{st.name} {st.avg():.2f} {st.rank()}")