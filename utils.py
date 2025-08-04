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