"""
Лабораторная работа №2 "Методы уточнения корней"
Гаев Дмитрий ИУ7-24Б

Назначение программы: приложение для уточнения корней методом Стефансона
"""

import tkinter as tk  # импорт tkinter
from tkinter import ttk
from typing import Any

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from numpy import ndarray, dtype, floating

from logic import find_roots, is_valid
import sympy as sp


class AppGUI:  # создание класса интерфейса для приложения
    def __init__(self, master):
        self.app = master

        master.title("Уточнение корней методом Стефансона")  # заголовок окна
        for row in range(8):
            app.grid_rowconfigure(row, weight=1)  # добавление веса строкам
        for col in range(4):
            app.grid_columnconfigure(col, weight=1)  # добавление веса столбцам

        menu = tk.Menu(app)  # создание меню
        app.config(menu=menu)  # добавление меню в приложение
        info_menu = tk.Menu(menu)  # создание меню информации
        info_menu.add_command(label="Описание программы", font=("Arial", 20), command=lambda: info_win())  # команда
        # привязанная к меню
        info_menu.add_command(label="Коды ошибок", font=("Arial", 20), command=lambda: error_codes_win())
        menu.add_cascade(label="Справка", font=("Arial", 20), menu=info_menu)  # текст меню

        label_a = tk.Label(text="Начало отрезка: ", font=("Arial", 20))  # надпись для ввода
        label_a.grid(row=0, column=0, columnspan=2, padx=(10, 5), pady=(10, 5), sticky="nsew")  # расположение надписи
        
        entry_a = tk.Entry(font=("Arial", 20), width=3)  # поле для ввода начала отрезка
        entry_a.grid(row=0, column=2, padx=(5, 10), pady=(5, 5), sticky="nsew")  # расположение поля для ввода

        label_b = tk.Label(text="Конец отрезка: ", font=("Arial", 20))  # надпись для ввода
        label_b.grid(row=1, column=0, columnspan=2, padx=(10, 5), pady=(5, 5), sticky="nsew")  # расположение надписи

        entry_b = tk.Entry(font=("Arial", 20), width=3)  # поле для ввода конца отрезка
        entry_b.grid(row=1, column=2, padx=(5, 10), pady=(5, 5), sticky="nsew")  # расположение поля для ввода

        label_h = tk.Label(text="Шаг разбиения: ", font=("Arial", 20))  # надпись для ввода
        label_h.grid(row=2, column=0, columnspan=2, padx=(10, 5), pady=(5, 5), sticky="nsew")  # расположение надписи

        entry_h = tk.Entry(font=("Arial", 20), width=3)  # поле для ввода шага разбиения отрезка 
        entry_h.grid(row=2, column=2, padx=(5, 10), pady=(5, 5), sticky="nsew")  # расположение поля для ввода

        label_n_max = tk.Label(text="Макс. число итераций: ", font=("Arial", 20))  # надпись для ввода
        label_n_max.grid(row=3, column=0, columnspan=2, padx=(10, 5), pady=(5, 5), sticky="nsew")  # расположение надписи

        entry_n_max = tk.Entry(font=("Arial", 20), width=3)  # поле для ввода максимального количества итераций
        entry_n_max.grid(row=3, column=2, padx=(5, 10), pady=(5, 5), sticky="nsew")  # расположение поля для ввода
        
        label_a = tk.Label(text="Точность: ", font=("Arial", 20))  # надпись для ввода
        label_a.grid(row=4, column=0, columnspan=2, padx=(10, 5), pady=(5, 5), sticky="nsew")  # расположение надписи

        entry_eps = tk.Entry(font=("Arial", 20), width=3)  # поле для ввода точности вычисления
        entry_eps.grid(row=4, column=2, padx=(5, 10), pady=(5, 5), sticky="nsew")  # расположение поля для ввода

        label_func = tk.Label(text="Функция: ", font=("Arial", 20))  # надпись для ввода
        label_func.grid(row=5, column=0, padx=(10, 5), pady=(5, 5), sticky="nsew")

        entry_func = tk.Entry(font=("Arial", 17), width=5)
        entry_func.grid(row=5, column=1, columnspan=2, padx=(5, 10), pady=(5, 5), sticky="nsew")

        calc_button = tk.Button(text="Вычислить корни и построить график", font=("Arial", 20), command=lambda:
                                create_table_and_plot(entry_a.get(), entry_b.get(), entry_h.get(), entry_n_max.get(),
                                                      entry_eps.get(), entry_func.get()))  # кнопка начала вычислений
        calc_button.grid(row=6, column=0, columnspan=3, padx=(10, 10), pady=(5, 10), sticky="nsew")  # расположение
        # кнопки

        # создание холста для графика
        fig, ax = plt.subplots()
        canvas = FigureCanvasTkAgg(fig, master=app)
        canvas.get_tk_widget().grid(row=0, column=3, rowspan=7, padx=(20, 20), pady=(20, 20), sticky="nsew")

        # создание таблицы
        columns = ("#1", "#2", "#3", "#4", "#5", "#6")
        table = ttk.Treeview(master=app, columns=columns, show="headings")

        # заголовки таблицы
        table.heading("#1", text="Номер корня")
        table.heading("#2", text="Отрезок")
        table.heading("#3", text="x`")
        table.heading("#4", text="f(x`)")
        table.heading("#5", text="N итераций")
        table.heading("#6", text="Код ошибки")
        table.grid(row=7, column=0, columnspan=4, padx=(20, 20), pady=(20, 20), sticky="nsew")

        # стиль таблицы
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Arial", 20))
        style.configure("Treeview", font=("Arial", 20), rowheight=30)

        def f(x: float | ndarray[Any, dtype[floating[Any]]]) -> float:
            return sp.lambdify(sp.symbols('x'), sp.sympify(entry_func.get()), 'numpy')(x)

        def create_table_and_plot(a: str, b: str, h: str, n_max: str, eps: str, func: str):  # функция для создания таблицы и
            # графика
            flag, prompt = is_valid(a, b, h, n_max, eps, func)  # флаг проверки валидности и текст ошибки
            if flag:
                x_sym = sp.symbols('x')  # символьное выражение аргумента
                f_expr = sp.sympify(entry_func.get())  # символьное выражение функции
                f_prime_expr = sp.diff(f_expr, x_sym)  # символьное выражение первой производной
                f_double_prime_expr = sp.diff(f_prime_expr, x_sym)  # символьное выражение второй производной
                f_prime = sp.lambdify(x_sym, f_prime_expr, 'numpy')  # функция первой производной
                f_double_prime = sp.lambdify(x_sym, f_double_prime_expr, 'numpy')  # функция второй производной
                segments, roots, functions, iterations, err_codes = find_roots(f, float(a), float(b), float(h),
                                                                               int(n_max), float(eps))  # вычисление
                # корней и данных для таблицы
                extremes = find_roots(f_prime, float(a), float(b), float(h), int(n_max), float(eps))[1]  # вычисление
                # экстремумов
                inflection_points = find_roots(f_double_prime, float(a), float(b), float(h), int(n_max), float(eps))[1]
                # вычисление точек перегиба
                create_table(segments, roots, functions, iterations, err_codes)  # заполнение таблицы данными
                create_plot(float(a), float(b), float(h), roots, extremes, inflection_points)  # создание графика
            else:
                err_win(prompt)  # вызов окна ошибки

        def create_table(segments, roots, functions, iterations, err_codes):  # функция для заполнения таблицы
            for table_row in table.get_children():
                table.delete(table_row)  # очистка предыдущих данных
            for i in range(len(roots)):
                table.insert("", tk.END, values=[i + 1, segments[i], f"{roots[i]: 12.6g}", f"{functions[i]: .1e}",
                                                 iterations[i], err_codes[i]])  # добавление новых данных

        def create_plot(a: float, b: float, h: float, roots: list[float], extremes: list[float], inflection_points:
                        list[float]):  # функция для создания графика
            ax.clear()  # очистка предыдущего графика
            x = np.arange(a - h / 10, b + 2 * h / 10, h / 10)  # значения x
            y = f(x)  # формула для y
            ax.plot(x, y)  # создание графика
            ax.axhline(0, color="black", linewidth=0.5)  # горизонтальная ось
            ax.axvline(0, color="black", linewidth=0.5)  # вертикальная ось
            ax.set_title(f"График функции y = {entry_func.get()}")  # заголовок графика
            ax.grid()  # создание сетки
            plt.scatter(roots, [0 for _ in range(len(roots))], color="green", label="Корни", zorder=5, s=100)
            # корни на графике
            plt.scatter(extremes, [f(x) for x in extremes], color="red", label="Экстремумы", zorder=5, s=15)
            # экстремумы на графике
            plt.scatter(inflection_points, [f(x) for x in inflection_points], color="yellow", label="Точки перегиба",
                        zorder=5, s=15)  # точки перегиба на графике
            plt.legend()  # создание легенды графика
            canvas.draw()  # обновление холста

        def info_win():  # функция создания окна информации
            info_window = tk.Toplevel(app)  # создание окна
            info_window.title("Информация")  # заголовок окна
            lab_label = tk.Label(info_window, text="Лабораторная работа №2", font=("Arial", 25))  # надпись номера
            # лабораторной работы
            lab_label.pack()  # расположение надписи
            purpose_label = tk.Label(info_window, text="Назначение программы: приложение для\nуточнения корней методом"
                                                       " Стефансона", font=("Arial", 25))  # надпись назначения
            # программы
            purpose_label.pack()  # расположение надписи
            author_label = tk.Label(info_window, text="Автор: Гаев Дмитрий ИУ7-24Б", font=("Arial", 25))  # надпись
            # автора работы
            author_label.pack()  # расположение надписи

        def error_codes_win():  # функция создания окна подсказки
            error_codes_window = tk.Toplevel(app)  # создание окна
            error_codes_window.title("Коды ошибок")  # заголовок окна
            label = tk.Label(error_codes_window, text="Коды ошибок:", font=("Arial", 25))
            label.pack()  # расположение надписи
            code_0_label = tk.Label(error_codes_window, text="0 - корень вычислен успешно", font=("Arial", 20))
            code_0_label.pack()  # расположение надписи
            code_1_label = tk.Label(error_codes_window, text="1 - превышен лимит итераций", font=("Arial", 20)) 
            code_1_label.pack()  # расположение надписи
            code_2_label = tk.Label(error_codes_window, text="2 - деление на ноль", font=("Arial", 20))
            code_2_label.pack()  # расположение надписи

        def err_win(prompt: str):  # функция создания окна ошибки
            err_window = tk.Toplevel(app)  # создание окна
            err_window.title("Ошибка")  # заголовок окна
            err_label = tk.Label(err_window, text=prompt, font=("Arial", 25))  # надпись об ошибке
            err_label.pack()  # расположение надписи


if __name__ == "__main__":
    app = tk.Tk()  # создание приложения
    gui = AppGUI(app)  # привязка интерфейса к приложению
    app.mainloop()  # бесконечный цикл запуска приложения
