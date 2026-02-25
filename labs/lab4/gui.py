"""
Лабораторная работа №4
Автор: Гаев Дмитрий ИУ7-24Б
Назначение программы: нахождение прямой, пересекающей наибольшее количество окружностей
"""

import tkinter as tk
from tkinter.messagebox import showerror

from logic import is_dot_valid, is_radius_valid, find_max_intersections_line

DOT_RADIUS = 3
K = 1000

class AppGUI:
    def __init__(self, master):
        self.master = master
        master.title("Решение планиметрических задач")

        for row in range(7):
            master.grid_rowconfigure(row, weight=1)
        for col in range(5):
            master.grid_columnconfigure(col, weight=1)

        menu = tk.Menu(master)
        master.config(menu=menu)
        info_menu = tk.Menu(menu, tearoff=0)
        info_menu.add_command(label="Описание программы", font=("Arial", 15), command=lambda: self.info_win())
        menu.add_cascade(label="Справка", font=("Arial", 15), menu=info_menu)

        self.dot_entry = tk.Entry(font=("Arial", 15), width=5)
        self.dot_entry.grid(row=0, column=0, columnspan=2, sticky="nsew")

        self.dot_add_btn = tk.Button(text="Добавить точку", font=("Arial", 15), command=lambda: self.entry_add_dot(self.dot_entry.get()))
        self.dot_add_btn.grid(row=0, column=2, columnspan=2, sticky="nsew")

        self.dots_list = tk.Listbox(font=("Arial", 15), width=15, height=7)
        self.dots_list.grid(row=1, column=0, columnspan=4, sticky="nsew")
        self.dots_list.yview_scroll(number=1, what="units")

        self.center_dot_entry = tk.Entry(font=("Arial", 15), width=10)
        self.center_dot_entry.grid(row=2, column=0, sticky="nsew")

        self.radius_lbl = tk.Label(text="R=", font=("Arial", 15))
        self.radius_lbl.grid(row=2, column=1, sticky="nsew")

        self.radius_entry = tk.Entry(font=("Arial", 15), width=7)
        self.radius_entry.grid(row=2, column=2, sticky="nsew")

        self.circle_add_btn = tk.Button(text="Добавить окружность", font=("Arial", 15), command=lambda:
        self.entry_add_circle(self.center_dot_entry.get(), self.radius_entry.get()))

        self.circle_add_btn.grid(row=2, column=3, sticky="nsew")
        self.circles_list = tk.Listbox(font=("Arial", 15), width=15, height=5)

        self.circles_list.grid(row=3, column=0, columnspan=4, sticky="nsew")
        self.circles_list.yview_scroll(number=1, what="units")

        self.canvas = tk.Canvas(width=500, height=100, background="white")
        self.canvas.grid(row=0, column=4, rowspan=7, sticky="nsew")
        self.canvas.bind("<Button-1>", lambda e: self.canvas_add_dot(e.x, e.y))
        self.canvas.bind("<Button-3>", lambda e: self.canvas_add_circle(e.x, e.y))
        self.canvas.bind("<B3-Motion>", lambda e: self.canvas_update_radius(e.x, e.y))
        self.canvas.bind("<ButtonRelease-3>", lambda e: self.canvas_stop_updating())

        self.result_btn = tk.Button(text="Получить результат", font=("Arial", 15), width=12, command=lambda: self.find_line())
        self.result_btn.grid(row=4, column=0, columnspan=4, sticky="nsew")

        self.result_list = tk.Listbox(font=("Arial", 15), width=15, height=2)
        self.result_list.grid(row=5, column=0, columnspan=4, sticky="nsew")

        self.clear_result_btn = tk.Button(text="Очистить результат", font=("Arial", 15), width=19, command=lambda: self.clear_result())
        self.clear_result_btn.grid(row=6, column=0, columnspan=2, sticky="nsew")

        self.clear_all_btn = tk.Button(text="Очистить все", font=("Arial", 15), width=12, command=lambda: self.clear_all())
        self.clear_all_btn.grid(row=6, column=2, columnspan=2, sticky="nsew")


        self.dots = []
        self.circles = []
        self.circle_x, self.circle_y, self.radius, self.circle = None, None, None, None
        self.result_line = None


    def entry_add_dot(self, dot: str):
        flag, prompt = is_dot_valid(dot)
        if flag:
            dot_x, dot_y = dot.split()
            if (dot_x, dot_y) not in self.dots:
                self.dots_list.insert(tk.END, f"({dot_x}, {dot_y})")
                self.dot_entry.delete(0, tk.END)
                dot_x, dot_y = int(dot_x), int(dot_y)
                self.canvas.create_oval(dot_x - DOT_RADIUS, dot_y - DOT_RADIUS,
                                    dot_x + DOT_RADIUS, dot_y + DOT_RADIUS, fill="#000000")
                self.dots.append((dot_x, dot_y))
        else:
            showerror("Ошибка!", prompt)


    def canvas_add_dot(self, dot_x, dot_y):
        if (dot_x, dot_y) not in self.dots:
            self.dots_list.insert(tk.END, f"({dot_x}, {dot_y})")
            self.dot_entry.delete(0, tk.END)
            self.canvas.create_oval(int(dot_x) - DOT_RADIUS, int(dot_y) - DOT_RADIUS,
                                int(dot_x) + DOT_RADIUS, int(dot_y) + DOT_RADIUS, fill="#000000")
            self.dots.append((dot_x, dot_y))


    def entry_add_circle(self, center: str, radius: str):
        flag1, prompt1 = is_dot_valid(center)
        flag2, prompt2 = is_radius_valid(radius)
        if flag1 and flag2:
            center_x, center_y = center.split()
            if (center_x, center_y, center) not in self.circles:
                self.circles_list.insert(tk.END, f"({center_x}, {center_y}) R = {radius}")
                self.center_dot_entry.delete(0, tk.END)
                self.radius_entry.delete(0, tk.END)
                dot_x, dot_y, radius = int(center_x), int(center_y), int(radius)
                self.canvas.create_oval(dot_x - radius, dot_y - radius, dot_x + radius, dot_y + radius)
        else:
            if not flag1:
                showerror("Ошибка!", prompt1)
            elif not flag2:
                showerror("Ошибка!", prompt2)


    def canvas_add_circle(self, dot_x, dot_y):
        self.circle = self.canvas.create_oval(int(dot_x) - DOT_RADIUS, int(dot_y) - DOT_RADIUS,
                                int(dot_x) + DOT_RADIUS, int(dot_y) + DOT_RADIUS)
        self.circle_x = dot_x
        self.circle_y = dot_y


    def canvas_update_radius(self, pos_x, pos_y):
        self.radius = int(((self.circle_x - pos_x)**2 + (self.circle_y - pos_y)**2)**0.5)
        self.canvas.coords(self.circle, self.circle_x - self.radius, self.circle_y - self.radius, self.circle_x +
                           self.radius, self.circle_y + self.radius)


    def canvas_stop_updating(self):
        if (self.circle_x, self.circle_y, self.radius) not in self.circles:
            self.circles.append((self.circle_x, self.circle_y, self.radius))
            self.circles_list.insert(tk.END, f"({self.circle_x}, {self.circle_y}) R = {self.radius}")
        self.circle_x, self.circle_y, self.radius, self.circle = None, None, None, None


    def find_line(self):
        self.clear_result()
        flag, dots = find_max_intersections_line(self.dots, self.circles)
        if flag:
            dot1, dot2 = dots
            dot1_x, dot1_y = dot1
            dot2_x, dot2_y = dot2
            self.result_line = self.canvas.create_line(dot1_x - K * (dot2_x - dot1_x), dot1_y - K * (dot2_y - dot1_y),
                                    dot2_x + K * (dot2_x - dot1_x), dot2_y + K * (dot2_y - dot1_y), fill="#0000FF")
            self.result_list.insert(tk.END, f"Первая точка: ({dot1_x}, {dot1_y})")
            self.result_list.insert(tk.END, f"Вторая точка: ({dot2_x}, {dot2_y})")
        else:
            showerror("Ошибка", "Прямых, пересекающих окружности нет")


    def clear_result(self):
        self.result_list.delete(0, tk.END)
        self.canvas.delete(self.result_line)


    def clear_all(self):
        self.dots_list.delete(0, tk.END)
        self.circles_list.delete(0, tk.END)
        self.result_list.delete(0, tk.END)
        self.canvas.delete("all")
        self.dots.clear()
        self.circles.clear()


    def info_win(self):  # функция создания окна информации
        info_window = tk.Toplevel(self.master)  # создание окна
        info_window.title("Информация")  # заголовок окна
        lab_label = tk.Label(info_window, text="Лабораторная работа №4", font=("Arial", 15))  # надпись номера
        # лабораторной работы
        lab_label.pack()  # расположение надписи
        purpose_label = tk.Label(info_window, text="Назначение программы: нахождение прямой, \n пересекающей наибольшее"
                                                   "количество окружностей", font=("Arial", 15))  # надпись назначения
        # программы
        purpose_label.pack()  # расположение надписи
        author_label = tk.Label(info_window, text="Автор: Гаев Дмитрий ИУ7-24Б", font=("Arial", 15))  # надпись
        # автора работы
        author_label.pack()  # расположение надписи


if __name__ == "__main__":
    root = tk.Tk()
    app = AppGUI(root)
    root.mainloop()
