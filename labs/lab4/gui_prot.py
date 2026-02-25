import tkinter as tk
from tkinter.messagebox import showerror

from logic_prot import find_triangle

DOT_RADIUS = 3

class AppGUI:
    def __init__(self, master):
        self.master = master
        master.title("Решение планиметрических задач")

        for row in range(2):
            master.grid_rowconfigure(row, weight=1)
        for col in range(2):
            master.grid_columnconfigure(col, weight=1)

        self.dots = []

        self.canvas = tk.Canvas(width=500, height=500, background="white")
        self.canvas.grid(row=0, column=0, columnspan=2, sticky="nsew")
        self.canvas.bind("<Button-1>", lambda e: self.canvas_add_dot(e.x, e.y))

        self.result_btn = tk.Button(text="Получить результат", font=("Arial", 15), width=12,
                                    command=lambda: self.find_solution())
        self.result_btn.grid(row=1, column=0, sticky="nsew")

        self.clear_all_btn = tk.Button(text="Очистить все", font=("Arial", 15), width=12,
                                       command=lambda: self.clear())
        self.clear_all_btn.grid(row=1, column=1, sticky="nsew")


    def canvas_add_dot(self, dot_x, dot_y):
        if (dot_x, dot_y) not in self.dots:
            self.canvas.create_oval(int(dot_x) - DOT_RADIUS, int(dot_y) - DOT_RADIUS,
                                int(dot_x) + DOT_RADIUS, int(dot_y) + DOT_RADIUS, fill="#000000")
            self.dots.append((dot_x, dot_y))

    def find_solution(self):
        flag, dots = find_triangle(self.dots)
        if flag:
            dot1_x, dot1_y = dots[0]
            dot2_x, dot2_y = dots[1]
            dot3_x, dot3_y = dots[2]
            self.canvas.create_line(dot1_x, dot1_y, dot2_x, dot2_y, fill="#0000FF")
            self.canvas.create_line(dot1_x, dot1_y, dot3_x, dot3_y, fill="#0000FF")
            self.canvas.create_line(dot2_x, dot2_y, dot3_x, dot3_y, fill="#0000FF")
        else:
            showerror('Ошибка', 'Треугольник не найден!')

    def clear(self):
        self.canvas.delete("all")
        self.dots = []


if __name__ == "__main__":
    root = tk.Tk()
    app = AppGUI(root)
    root.mainloop()
