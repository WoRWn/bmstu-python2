from math import sin, cos

def is_valid(a: str, b: str, eps: str) -> tuple[bool, str]:
    flag = True
    prompt = ""
    try:
        float(a)
    except ValueError:
        flag = False
        if not prompt:
            prompt = "Неверно введено начало отрезка"
    try:
        float(b)
    except ValueError:
        flag = False
        if not prompt:
            prompt = "Неверно введен конец отрезка "
    try:
        float(eps)
    except ValueError:
        flag = False
        if not prompt:
            prompt = "Неверно введено значение точности"
    return flag, prompt

def f(x: float) -> float:
    return sin(x)

def f_prime(x: float) -> float:
    return cos(x)

def find_root(a: float, b: float, eps: float) -> float | None:
    for approx_x in [a, (a + b) / 2, b]:
        root = newton_method(approx_x, a, eps)
        # print(root)
        if a - eps < root < b + eps:
            return root

def newton_method(approx_x: float, a: float, eps: float) -> float:
    x1 = approx_x
    f_pr_a = f_prime(a)
    while abs(f(x1) / f_pr_a) > eps:
        if f_pr_a == 0:
            break
        x2 = x1 - f(x1) / f_pr_a
        x1 = x2
    return x1
