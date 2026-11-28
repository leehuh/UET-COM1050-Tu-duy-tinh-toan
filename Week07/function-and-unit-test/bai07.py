def cal(num1, num2, operator):
    if operator == "+":
        res = num1 + num2
    elif operator == "-":
        res = num1 - num2
    elif operator == "*":
        res = num1 * num2
    else:
        if num2 == 0:
            return None
        res = num1 / num2
    return res
num1 = float(input())
num2 = float(input())
operator = input().strip()
print(cal(num1, num2, operator))