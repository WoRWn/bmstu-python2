"""
Лабораторная работа №1 "Калькулятор систем счисления"
Гаев Дмитрий ИУ7-24Б

Назначение программы: калькулятор в семеричной системе счисления
"""


import tkinter as tk  # импорт tkinter
from logic import calculate_expression  # импорт логики для приложения


class AppGUI:  # создание класса интерфейса для приложения
    def __init__(self, master):
        self.app = master

        master.title("Калькулятор систем счисления")  # заголовок окна
        for i in range(5):
            app.grid_rowconfigure(i, weight=1)  # добавление веса строкам
        for i in range(4):
            app.grid_columnconfigure(i, weight=1)  # добавление веса столбцам

        menu = tk.Menu(app)  # создание меню
        app.config(menu=menu)  # добавление меню в приложение
        info_menu = tk.Menu(menu)  # создание меню информации
        menu.add_cascade(label="Информация", menu=info_menu)  # текст меню
        info_menu.add_command(label="Открыть окно информации", command=lambda: info_win())  # команда привязанная к меню

        entry = tk.Entry(font=("Arial", 25))  # поле для ввода арифметических выражений
        entry.grid(row=0, column=0, columnspan=4, sticky="nsew")  # расположение поля для ввода
        entry.focus()  # фокус на поле для ввода
        entry.bind('<Return>', lambda event: calculate_expression(entry.get()))  # вычисление значения по нажатию кнопки
        # Enter

        button_0 = tk.Button(text="0", font=25, width=5, command=lambda: add_to_calculation("0"))
        button_0.grid(row=1, column=0, pady=(10, 5), padx=(10, 5), sticky="nsew")  # расположение кнопки "0"

        button_1 = tk.Button(text="1", font=25, width=5, command=lambda: add_to_calculation("1"))
        button_1.grid(row=1, column=1, pady=(10, 5), padx=(5, 5), sticky="nsew")  # расположение кнопки "1"

        button_2 = tk.Button(text="2", font=25, width=5, command=lambda: add_to_calculation("2"))
        button_2.grid(row=1, column=2, pady=(10, 5), padx=(5, 5), sticky="nsew")  # расположение кнопки "2"

        button_plus = tk.Button(text="+", font=25, width=5, command=lambda: add_to_calculation("+"))
        button_plus.grid(row=1, column=3, pady=(10, 5), padx=(5, 10), sticky="nsew")  # расположение кнопки "+"

        button_3 = tk.Button(text="3", font=25, width=5, command=lambda: add_to_calculation("3"))
        button_3.grid(row=2, column=0, pady=(5, 5), padx=(10, 5), sticky="nsew")  # расположение кнопки "3"

        button_4 = tk.Button(text="4", font=25, width=5, command=lambda: add_to_calculation("4"))
        button_4.grid(row=2, column=1, pady=(5, 5), padx=(5, 5), sticky="nsew")  # расположение кнопки "4"

        button_5 = tk.Button(text="5", font=25, width=5, command=lambda: add_to_calculation("5"))
        button_5.grid(row=2, column=2, pady=(5, 5), padx=(5, 5), sticky="nsew")  # расположение кнопки "5"

        button_minus = tk.Button(text="-", font=25, width=5, command=lambda: add_to_calculation("-"))
        button_minus.grid(row=2, column=3, pady=(5, 5), padx=(5, 10), sticky="nsew")  # расположение кнопки "-"

        button_6 = tk.Button(text="6", font=25, width=5, command=lambda: add_to_calculation("6"))
        button_6.grid(row=3, column=0, pady=(5, 5), padx=(10, 5), sticky="nsew")  # расположение кнопки "6"

        button_comma = tk.Button(text=",", font=25, width=5, command=lambda: add_to_calculation(","))
        button_comma.grid(row=3, column=1, pady=(5, 5), padx=(5, 5), sticky="nsew")  # расположение кнопки ","

        button_delete = tk.Button(text="<=", font=25, width=5, command=lambda: delete_symbol())
        button_delete.grid(row=3, column=2, pady=(5, 5), padx=(5, 5), sticky="nsew")  # расположение кнопки удаления
        # символа

        button_clear = tk.Button(text="C", font=25, width=5, command=lambda: clear())
        button_clear.grid(row=3, column=3, pady=(5, 5), padx=(5, 10), sticky="nsew")  # расположение кнопки очистки поля
        # для ввода

        button_calculate = tk.Button(text="=", font=25, width=25, command=lambda: calc(entry.get()))
        button_calculate.grid(row=4, column=0, pady=(5, 5), padx=(10, 10), columnspan=4, sticky="nsew")  # расположение
        # кнопки вычисления значения

        def delete_symbol():  # функция для удаления символа в поле ввода
            entry.delete(len(entry.get()) - 1)

        def clear():  # функция для очистки поля ввода
            entry.delete(first=0, last=tk.END)

        def add_to_calculation(symbol: str):  # функция для добавления символа в поле ввода
            entry.insert(tk.END, symbol)

        def calc(expression: str):  # функция вычисления выражения
            clear()  # очистка поля ввода
            flag, result = calculate_expression(expression)  # флаг проверки валидности, результат вычисления
            if flag:  # если выражение прошло валидность
                entry.insert(0, result)  # вставка результата в поле для ввода
            else:
                err_win()  # вызов окна с уведомлением об ошибке

        def info_win():  # функция создания окна информации
            info_window = tk.Toplevel(app)  # создание окна
            info_window.title("Информация")  # заголовок окна
            lab_label = tk.Label(info_window, text="Лабораторная работа №1", font=("Arial", 25))  # надпись номера
            # лабораторной работы
            lab_label.pack()  # расположение надписи
            purpose_label = tk.Label(info_window, text="Назначение программы: калькулятор в \nсемеричной системе "
                                                       "счисления", font=("Arial", 25))  # надпись назначения программы
            purpose_label.pack()  # расположение надписи
            author_label = tk.Label(info_window, text="Автор: Гаев Дмитрий ИУ7-24Б", font=("Arial", 25))  # надпись
            # автора работы
            author_label.pack()  # расположение надписи

        def err_win():  # функция создания окна ошибки
            err_window = tk.Toplevel(app)  # создание окна
            err_window.title("Ошибка")  # заголовок окна
            err_label = tk.Label(err_window, text="Ошибочный формат!", font=("Arial", 25))  # надпись об ошибке
            err_label.pack()  # расположение надписи


if __name__ == "__main__":
    app = tk.Tk()  # создание приложения
    gui = AppGUI(app)  # привязка интерфейса к приложению
    app.mainloop()  # бесконечный цикл запуска приложения
