def summ(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        return "На нуль делить нельзя"
    return a / b

def poow(a, b):
    return a ** b

def main():
    while input("Чтобы выйти введи q, а чтобы продолжить нажми enter") != 'q':
        a = int(input("Введи число 1 "))
        b = int(input("Введи число 2 "))
        c = input("Введи знак операции: +, -, *, /, ^ ")

        if c == "+":
            print(summ(a, b))
        elif c == "-":
            print(sub(a, b))
        elif c == "*":
            print(mul(a, b))
        elif c == "/":
            print (div(a, b))
        elif c == "^":
            print (poow(a, b))
        else:
            print("Нет такой операции")



if __name__ == "__main__":
    main()