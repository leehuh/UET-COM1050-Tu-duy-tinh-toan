class Stack:
    def __init__(self):
        self.data = []

    def push(self, x: str):
        self.data.append(x)

    def pop(self):
        return self.data.pop()

    def top(self):
        return self.data[-1]

n = int(input())
st = Stack()

for _ in range(n):
    parts = input().split()
    if parts[0] == "PUSH":
        st.push(parts[1])
    elif parts[0] == "POP":
        st.pop()
    elif parts[0] == "TOP":
        print(st.top())