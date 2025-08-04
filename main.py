from utils import  *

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