import numpy as np
import sympy as sp
x = sp.symbols('x')

def is_valid(a: str, b: str, h: str, n_max: str, eps: str, func: str) -> tuple[bool, str]:  # функция проверки на валидность
    flag = True  # флаг
    prompt = ""  # текст ошибки
    try:
        a = float(a)  # проверка начала отрезка
    except ValueError:
        flag = False
        prompt = "Начало отрезка должно быть числовым значением"
    try:
        b = float(b)  # проверка конца отрезка
    except ValueError:
        flag = False
        if not prompt:
            prompt = "Конец отрезка должно быть числовым значением"
    if float(b) - float(a) <= 0:
        flag = False
        if not prompt:
            prompt = "Начало отрезка должно быть меньше конца отрезка"
    try:
        h = float(h)  # проверка шага разбиения
        if abs(float(a) - float(b)) < h:  # проверка на то, что шаг разбиения меньше отрезка
            flag = False
            if not prompt:
                prompt = "Шаг разбиения должен быть меньше отрезка"
        elif h <= 0:
            flag = False
            if not prompt:
                prompt = "Шаг разбиения должен быть больше нуля"
    except ValueError:
        flag = False
        if not prompt:
            prompt = "Шаг разбиения должен быть числовым значением"
    try:
        n_max = int(n_max)  # проверка макс числа итераций
        if n_max <= 0:  # проверка на то, что число итераций положительное
            flag = False
            if not prompt:
                prompt = "Макс. число итераций должно быть целым положительным числом"
    except ValueError:
        flag = False
        if not prompt:
            prompt = "Макс. число итераций должно быть целым положительным числом"
    try:
        eps = float(eps)  # проверка значения точности
    except ValueError:
        flag = False
        if not prompt:
            prompt = "Точность должна быть числовым значением"
    with np.errstate(divide="ignore", invalid="ignore"):
        try:
            sp.lambdify(sp.symbols('x'), sp.sympify(func), 'numpy')((a + b) / 2)
        except ZeroDivisionError:
            sp.lambdify(sp.symbols('x'), sp.sympify(func), 'numpy')(a / 2)
        except (TypeError, sp.SympifyError):
            flag = False
            if not prompt:
                prompt = "Функция введена некорректно"
    return flag, prompt  # возвращение флага и текста ошибки


def is_unique(roots: list[float], new_root: float, eps: float) -> bool:  # функция для проверки корней на уникальность
    flag = True  # флаг
    for root in roots:
        if abs(root - new_root) < eps:  # проверка корня
            flag = False
    return flag  # возвращение флага


def find_roots(func: callable, a: float, b: float, h: float, n_max: int, eps: float) -> tuple[list[str], list[float],
                    list[float], list[int], list[int]]:  # функция поиска корней и сопутствующих данных
    segments, roots, functions, iterations, err_codes = list(), list(), list(), list(), list()
    x_start = a  # начало отрезка
    with np.errstate(divide="ignore", invalid="ignore"):
        while x_start + h <= b:
            x_end = x_start + h  # конец отрезка
            for approx_x in [x_start, (x_start + x_end) / 2, x_end]:
                root, n, err_code = find_root_stefansson_method(func, approx_x, n_max, eps)  # корень, кол-во итераций, код ошибки
                try:
                    func(root)
                except ZeroDivisionError:
                    continue
                try:
                    if x_start <= root <= x_end and (n == n_max and eps < abs(func(root)) < eps * 1000 or abs(func(root)) < eps) \
                        and is_unique(roots, root, eps):  # если корень находится внутри отрезка и уникален
                        segments.append(f"[{x_start:7.6g};{x_end:7.6g}]")  # добавление отрезка
                        roots.append(root)  # добавление корня
                        functions.append(func(root))  # добавление значения функции
                        iterations.append(n)  # добавление кол-ва итераций
                        err_codes.append(err_code)  # добавление кода ошибки
                        break
                except TypeError:
                    continue
            x_start = x_end  # конец отрезка становится началом нового
        if x_start != b:
            x_end = b
            for approx_x in [(x_start + x_end) / 2, x_end]:
                root, n, err_code = find_root_stefansson_method(func, approx_x, n_max, eps)  # корень, кол-во итераций, код ошибки
                try:
                    func(root)
                except ZeroDivisionError:
                    continue
                try:
                    if x_start <= root <= x_end and (n == n_max and eps < abs(func(root)) < eps * 1000 or abs(func(root)) < eps) \
                        and is_unique(roots, root, eps):  # если корень находится внутри отрезка и уникален
                        segments.append(f"[{x_start:7.6g};{x_end:7.6g}]")  # добавление отрезка
                        roots.append(root)  # добавление корня
                        functions.append(func(root))  # добавление значения функции
                        iterations.append(n)  # добавление кол-ва итераций
                        err_codes.append(err_code)  # добавление кода ошибки
                except TypeError:
                    continue
    return segments, roots, functions, iterations, err_codes  # возвращение отрезков, корней, значений функций, кол-ва итераций и кодов ошибок


def find_root_stefansson_method(func: callable, root: float, n_max: int, eps: float) -> tuple[float, int, int]:
    x1 = x2 = root
    err_code = 0
    iterations = 0
    with np.errstate(divide="ignore", invalid="ignore"):
        for n in range(n_max + 1):
            try:
                f_x1 = func(x1)
                f_x1_plus_f = func(x1 + f_x1)
                denominator = f_x1_plus_f - f_x1
                if abs(denominator) < eps:
                    err_code = 2
                    break
                x2 = x1 - (f_x1**2) / denominator
                x1 = x2
                if abs(func(x2)) < eps:
                    iterations = n
                    break
            except ZeroDivisionError:
                err_code = 2
                break
        else:
            iterations = n_max
            err_code = 1
    return x2, iterations, err_code