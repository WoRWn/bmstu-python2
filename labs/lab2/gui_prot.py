from logic_prot import find_root, is_valid
import tkinter as tk


class AppGUI:  # создание класса интерфейса для приложения
    def __init__(self, master):
        self.app = master

        master.title("Уточнение корней упрощенным методом Ньютона")  # заголовок окна
        for row in range(5):
            app.grid_rowconfigure(row, weight=1)  # добавление веса строкам
        for col in range(2):
            app.grid_columnconfigure(col, weight=1)  # добавление веса столбцам

        label_a = tk.Label(text="Начало отрезка: ", font=("Arial", 20))
        label_a.grid(row=0, column=0, padx=(10, 5), pady=(10, 5), sticky="nsew")

        entry_a = tk.Entry(font=("Arial", 20), width=10)
        entry_a.grid(row=0, column=1, padx=(5, 10), pady=(5, 5), sticky="nsew")

        label_b = tk.Label(text="Конец отрезка: ", font=("Arial", 20))
        label_b.grid(row=1, column=0, padx=(10, 5), pady=(5, 5), sticky="nsew")

        entry_b = tk.Entry(font=("Arial", 20), width=10)
        entry_b.grid(row=1, column=1, padx=(5, 10), pady=(5, 5), sticky="nsew")

        label_eps = tk.Label(text="Точность: ", font=("Arial", 20))
        label_eps.grid(row=2, column=0, padx=(10, 5), pady=(5, 5), sticky="nsew")

        entry_eps = tk.Entry(font=("Arial", 20), width=10)  # поле для ввода точности вычисления
        entry_eps.grid(row=2, column=1, padx=(5, 10), pady=(5, 5), sticky="nsew")  # расположение поля для ввода

        calc_button = tk.Button(text='Вычислить', font=("Arial", 20), command=lambda: calc(entry_a.get(),
                                                                        entry_b.get(), entry_eps.get()))
        calc_button.grid(row=3, column=0, columnspan=2, padx=(10, 10), pady=(5, 10), sticky="nsew")

        result_label = tk.Label(text="Результат: ", font=("Arial", 20))
        result_label.grid(row=4, column=0, padx=(10, 5), pady=(5, 5), sticky="nsew")

        entry_result = tk.Entry(font=("Arial", 20), width=10)
        entry_result.grid(row=4, column=1, padx=(5, 10), pady=(5, 5), sticky="nsew")

        def calc(a: str, b: str, eps: str):
            entry_result.delete(0, tk.END)
            flag, prompt = is_valid(a, b, eps)
            if flag:
                result = find_root(float(a), float(b), float(eps))
                if result is not None:
                    entry_result.insert(0, str(f'{result:7.6g}'))
                else:
                    err_win("Корень вычислить не удалось")
            else:
                err_win(prompt)

        def err_win(prompt: str):
            err_window = tk.Toplevel(app)
            err_window.title("Ошибка")
            err_label = tk.Label(err_window, text=prompt, font=("Arial", 25))
            err_label.pack()


if __name__ == "__main__":
    app = tk.Tk()
    gui = AppGUI(app)
    app.mainloop()
