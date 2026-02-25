import tkinter as tk
from tkinter import filedialog
from tkinter.messagebox import showerror
from re import fullmatch
import subprocess
from PIL import Image
from logic_prot import discolor


class AppGUI:
    def __init__(self, master):
        self.master = master
        master.title("Сокрытие информации в изображении")

        for row in range(3):
            master.grid_rowconfigure(row, weight=1)
        for col in range(2):
            master.grid_columnconfigure(col, weight=1)

        menu = tk.Menu(master)
        master.config(menu=menu)
        info_menu = tk.Menu(menu, tearoff=0)
        info_menu.add_command(label="Описание программы", font=("Arial", 25), command=lambda: self.info_win())
        menu.add_cascade(label="Справка", font=("Arial", 25), menu=info_menu)

        self.image_path = ""
        tk.Button(text="Выбрать изображение", font=("Arial", 25), command=lambda:
        choose_image()).grid(row=0, column=0, columnspan=2, padx=(10, 10), pady=(10, 5), sticky="nsew")
        image_label1 = tk.Label(text="Изображение: ", font=("Arial", 25))
        image_label1.grid(row=1, column=0, padx=(10, 5), pady=(5, 5), sticky="nsew")
        image_label2 = tk.Label(text="", font=("Arial", 25, "underline"), cursor="hand2", fg="blue")
        image_label2.grid(row=1, column=1, padx=(5, 10), pady=(5, 5), sticky="nsew")
        image_label2.bind("<Button-1>", lambda e: open_image())
        self.discolored_image = None
        tk.Button(text="Обесцветить изображение", font=("Arial", 25), command=lambda:
        discolor_image(self.image_path)).grid(row=2, column=0, columnspan=2, padx=(10, 10),
                                                                 pady=(5, 5), sticky="nsew")

        def choose_image():
            file_path = filedialog.askopenfilename(title="Выберите исходное изображение",
                                                   filetypes=(("Изображения BMP", "*.bmp"), ("Все файлы", "*.*")))
            if file_path and fullmatch(r".*\.bmp$", file_path):
                self.image_path = file_path
                image_label2["text"] = file_path.split('/')[-1]
            else:
                showerror("Ошибка", "Неверный формат файла!")

        def discolor_image(file_path: str):
            if file_path:
                discolored_image = discolor(Image.open(file_path))
                self.discolored_image = discolored_image
                save_path = filedialog.asksaveasfilename(title="Сохранить как...", defaultextension=".bmp",
                                                             filetypes=[("Изображения BMP", "*.bmp")])
                if save_path:
                    self.discolored_image.save(save_path)
                else:
                    showerror("Ошибка", "Сначала выберите изображение!")
            else:
                showerror("Ошибка", "Сначала выберите изображение!")

        def open_image():
            if self.image_path:
                subprocess.run(["xdg-open", self.image_path], check=True)
            else:
                showerror("Ошибка", "Сначала выберите изображение!")



    def info_win(self):  # функция создания окна информации
        info_window = tk.Toplevel(self.master)  # создание окна
        info_window.title("Информация")  # заголовок окна
        lab_label = tk.Label(info_window, text="Лабораторная работа №3 Защита", font=("Arial", 25))  # надпись номера
        # лабораторной работы
        lab_label.pack()  # расположение надписи
        purpose_label = tk.Label(info_window, text="Назначение программы: обесцвечивание изображения",
                                 font=("Arial", 25))  # надпись назначения
        # программы
        purpose_label.pack()  # расположение надписи
        author_label = tk.Label(info_window, text="Автор: Гаев Дмитрий ИУ7-24Б", font=("Arial", 25))  # надпись
        # автора работы
        author_label.pack()  # расположение надписи


if __name__ == "__main__":
    root = tk.Tk()
    app = AppGUI(root)
    root.mainloop()
