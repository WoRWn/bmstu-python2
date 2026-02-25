from re import fullmatch  # импорт re


def is_valid(calculation: str) -> bool:  # функция для проверки валидности выражения
    return fullmatch("^[+-]?[0-6]+(,[0-6]+)?([+-][0-6]+(,[0-6]+)?)+$", calculation) is not None or calculation == ""


def calculate_expression(calculation: str) -> (bool, str):  # функция для разделения выражения из нескольких операций
    # на примеры, кумулятивно считает результат для всего выражения и записывает его результат в поле ввода
    if is_valid(calculation):  # проверка на валидность выражения
        num, num1, num2, operator = "", "", "", ""  # текущее число, первое число, второе число, оператор
        for i in range(len(calculation)):  # проход по выражению
            sym = calculation[i]  # текущий символ
            if i == len(calculation) - 1 or (sym in "+-" and operator):  # если последний символ всего выражения или
                # конец примера
                if i == len(calculation) - 1:  # если последний символ всего выражения
                    num2 = num + sym  # второе число складывается из текущего числа и из последнего символа
                else:
                    num2 = num  # второе число приравнивается к текущему
                num1 = calculate(num1, num2, operator)  # вычисление примера и запись в первое число
                if sym in "+-" and operator:  # если конец примера
                    operator = sym  # обновление оператора
                num2, num = "", ""  # очистка второго числа и текущего числа
            elif i == 0 and (sym in "+-" and not operator):  # если первый символ является знаком
                if sym == "-":  # если символ - минус
                    num += sym  # запись в текущее число
            else:
                if sym not in "+-":  # если символ не оператор
                    num += sym  # запись в текущее число
                elif sym in "+-":  # если символ оператор
                    operator = sym  # запись в оператор
                    num1 = num  # первое число приравнивается к текущему
                    num = ""  # очистка текущего числа
        return True, num1  # возвращение флага True и результата вычисления выражения
    else:
        return False, ""  # возвращение флага False и результата вычисления выражения


def calculate(num1: str, num2: str, operator: str) -> str:  # функция разделения чисел на разряды
    if "," in num1:  # если первое число дробное
        num1_integer = [sym for sym in num1.split(",")[0]]  # целая часть первого числа
        num1_fractional = [sym for sym in num1.split(",")[1]]  # дробная часть первого числа
    else:
        num1_integer = [sym for sym in num1]  # целая часть первого числа
        num1_fractional = []  # дробная часть первого числа
    if "," in num2:  # если второе число дробное
        num2_integer = [sym for sym in num2.split(",")[0]]  # целая часть второго числа
        num2_fractional = [sym for sym in num2.split(",")[1]]  # дробная часть второго числа
    else:
        num2_integer = [sym for sym in num2]  # целая часть второго числа
        num2_fractional = []  # дробная часть второго числа
    if len(num1_fractional) > len(num2_fractional):  # если число разрядов дробной части первого числа больше
        num2_fractional += ['0'] * (len(num1_fractional) - len(num2_fractional))  # дополнение разрядами второго числа
    else:
        num1_fractional += ['0'] * (len(num2_fractional) - len(num1_fractional))  # дополнение разрядами первого числа
    is_negative = False  # флаг проверки первого числа на отрицательность
    if float(num1.replace(',', '.')) <= 0:  # если первое число отрицательное
        is_negative = True  # смена значения флага
        num1_integer = num1_integer[1:]  # удаление минуса
    if len(num1_integer) > len(num2_integer):  # если число разрядов целой части первого числа больше
        num2_integer = ['0'] * (len(num1_integer) - len(num2_integer)) + num2_integer   # дополнение разрядами второго
        # числа
    else:
        num1_integer = ['0'] * (len(num2_integer) - len(num1_integer)) + num1_integer  # дополнение разрядами первого
        # числа
    if is_negative:  # если первое число отрицательное
        if operator == "+":  # если оператор сложение
            if float(num1.replace(',', '.').replace('-', '')) < float(num2.replace(',', '.')):  # если первое число
                # меньше второго
                return calculate_subtraction(num2_integer, num2_fractional, num1_integer, num1_fractional)  # вычисление
                # разности большего и меньшего чисел
            else:
                result = calculate_subtraction(num1_integer, num1_fractional, num2_integer, num2_fractional)  # вычисле-
                # ние разности большего и меньшего чисел
                return "-" + result if float(result.replace(",", ".")) != 0 else result  # возвращение отрицательного
                # результата
        else:
            result = calculate_addiction(num1_integer, num1_fractional, num2_integer, num2_fractional)  # вычисление
            # суммы двух чисел как положительных
            return "-" + result if float(result.replace(",", ".")) != 0 else result  # возвращение отрицательного
            # результата
    if operator == "+":  # если оператор сложение
        return calculate_addiction(num1_integer, num1_fractional, num2_integer, num2_fractional)  # вычисление суммы
    else:
        if float(num1.replace(',', '.')) < float(num2.replace(',', '.')):  # если первое число меньше второго
            result = calculate_subtraction(num2_integer, num2_fractional, num1_integer, num1_fractional)  # вычисление
            # разности большего и меньшего чисел
            return "-" + result if float(result.replace(",", ".")) != 0 else result  # возвращение отрицательного
            # результата
        else:
            return calculate_subtraction(num1_integer, num1_fractional, num2_integer, num2_fractional)  # вычисление
            # разности большего и меньшего чисел


def calculate_addiction(num1_integer: list[str], num1_fractional: list[str], num2_integer: list[str],
                        num2_fractional: list[str]) -> str:  # функция для сложения двух чисел в семеричной сс
    result = ""  # результат
    overflow = 0  # переполнение
    for i in range(len(num1_fractional) - 1, -1, -1):  # проход по дробным разрядам с конца
        digit1 = int(num1_fractional[i])  # цифра в текущем разряде первого числа
        digit2 = int(num2_fractional[i])  # цифра в текущем разряде второго числа
        digit = digit1 + digit2 + overflow  # сумма для текущего разряда
        overflow = digit // 7  # вычисление переполнения
        digit %= 7  # приведение разряда к семеричной сс
        result += str(digit)  # запись разряда в результат
    if len(result) > 0:  # если число имеет дробные разряды
        result += ","  # добавление запятой в число
    for i in range(len(num1_integer) - 1, -1, -1):  # проход по целым разрядам с конца
        digit1 = int(num1_integer[i])  # цифра в текущем разряде первого числа
        digit2 = int(num2_integer[i])  # цифра в текущем разряде второго числа
        digit = digit1 + digit2 + overflow  # сумма для текущего разряда
        overflow = digit // 7  # вычисление переполнения
        digit %= 7  # приведение разряда к семеричному виду
        result += str(digit)  # запись разряда в результат
    if overflow != 0:  # если осталось не добавленное переполнение
        result += str(overflow)  # добавление переполнения
    result = result[::-1]  # разворот результата
    while result.startswith("0") and len([sym for sym in result.split(',')[0]]) > 1:  # если есть лишние нули спереди
        result = result[1:]  # удаление первого символа
    while result.endswith("00") and "," in result:  # если есть лишние нули или запятая в конце
        result = result[:-1]  # удаление последнего символа
    return result


def calculate_subtraction(num1_integer: list[str], num1_fractional: list[str], num2_integer: list[str],
                          num2_fractional: list[str]) -> str:  # функция для вычитания двух чисел в семеричной сс
    result = ""  # результат
    borrow = 0  # "залог"
    for i in range(len(num1_fractional) - 1, -1, -1):  # проход по дробным разрядам с конца
        digit1 = int(num1_fractional[i])  # цифра в текущем разряде первого числа
        digit2 = int(num2_fractional[i])  # цифра в текущем разряде второго числа
        digit = digit1 - digit2 - borrow  # разность для текущего разряда
        if digit < 0:  # если разность отрицательная
            digit += 7  # приведение разряда к семеричному виду
            borrow = 1  # увеличение "залога"
        else:
            borrow = 0  # "залог" равен нулю
        result += str(digit)  # запись разряда в результат
    if len(result) > 0:  # если число имеет дробные разряды
        result += ","  # добавление запятой в число
    for i in range(max(len(num1_integer), len(num2_integer)) - 1, -1, -1):  # проход по целым разрядам с конца
        digit1 = int(num1_integer[i])  # цифра в текущем разряде первого числа
        digit2 = int(num2_integer[i])  # цифра в текущем разряде второго числа
        digit = digit1 - digit2 - borrow  # разность для текущего разряда
        if digit < 0:  # если разность отрицательная
            digit += 7  # приведение разряда к семеричному виду
            borrow = 1  # увеличение "залога"М
        else:
            borrow = 0  # "залог" равен нулю
        result += str(digit)  # запись разряда в результат
    result = result[::-1]  # разворот результата
    while result.startswith("0") and len([sym for sym in result.split(',')[0]]) > 1:  # если есть лишние нули спереди
        result = result[1:]  # удаление первого символа
    while result.endswith("00") and "," in result:  # если есть лишние нули или запятая в конце
        result = result[:-1]  # удаление последнего символа
    return result
