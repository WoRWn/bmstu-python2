import tkinter as tk
from tkinter import filedialog
from tkinter.messagebox import showerror
from re import fullmatch
import subprocess
from PIL import Image
from logic import encode, decode

class AppGUI:
    def __init__(self, master):
        self.master = master
        master.title("Сокрытие информации в изображении")

        for row in range(1):
            master.grid_rowconfigure(row, weight=1)
        for col in range(1):
            master.grid_columnconfigure(col, weight=1)

        menu = tk.Menu(master)
        master.config(menu=menu)
        info_menu = tk.Menu(menu, tearoff=0)
        info_menu.add_command(label="Описание программы", font=("Arial", 25), command=lambda: self.info_win())
        menu.add_cascade(label="Справка", font=("Arial", 25), menu=info_menu)

        self.encode_frame = EncodeFrame(master)
        self.decode_frame = DecodeFrame(master)

        switch_frame = tk.Frame(master)
        switch_frame.pack(pady=10, padx=(10, 10), fill="both", expand=True)
        
        tk.Button(switch_frame, text="Сокрытие строки", font=("Arial", 25),
                  command=lambda: self.show_frame("encode")).pack(side="left", fill="both", expand=True)
        tk.Button(switch_frame, text="Извлечение строки", font=("Arial", 25),
                  command=lambda: self.show_frame("decode")).pack(side="left", fill="both", expand=True)

        self.show_frame("encode")

    def show_frame(self, mode):
        if mode == "encode":
            self.encode_frame.pack(fill="both", expand=True)
            self.decode_frame.pack_forget()
        else:
            self.decode_frame.pack(fill="both", expand=True)
            self.encode_frame.pack_forget()

    def info_win(self):  # функция создания окна информации
        info_window = tk.Toplevel(self.master)  # создание окна
        info_window.title("Информация")  # заголовок окна
        lab_label = tk.Label(info_window, text="Лабораторная работа №3", font=("Arial", 25))  # надпись номера
        # лабораторной работы
        lab_label.pack()  # расположение надписи
        purpose_label = tk.Label(info_window, text="Назначение программы: сокрытие информации в изображении",
                                 font=("Arial", 25))  # надпись назначения
        # программы
        purpose_label.pack()  # расположение надписи
        author_label = tk.Label(info_window, text="Автор: Гаев Дмитрий ИУ7-24Б", font=("Arial", 25))  # надпись
        # автора работы
        author_label.pack()  # расположение надписи


class EncodeFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        for row in range(4):
            self.grid_rowconfigure(row, weight=1)
        for col in range(2):
            self.grid_columnconfigure(col, weight=1)
        self.image_path = ""
        tk.Button(self, text="Выбрать изображение", font=("Arial", 25), command=lambda:
        choose_image()).grid(row=0, column=0, columnspan=2, padx=(10, 10), pady=(10, 5), sticky="nsew")
        image_label1 = tk.Label(self, text="Изображение: ", font=("Arial", 25))
        image_label1.grid(row=1, column=0, padx=(10, 5), pady=(5, 5), sticky="nsew")
        image_label2 = tk.Label(self, text="", font=("Arial", 25, "underline"), cursor="hand2", fg="blue")
        image_label2.grid(row=1, column=1, padx=(5, 10), pady=(5, 5), sticky="nsew")
        image_label2.bind("<Button-1>", lambda e: open_image())
        tk.Label(self, text="Введите строку: ", font=("Arial", 25)).grid(row=2, column=0, padx=(10, 5), pady=(5, 5),
                                                                         sticky="nsew")
        string_entry = tk.Entry(self, font=("Arial", 25), width=15)
        string_entry.grid(row=2, column=1, padx=(10, 5), pady=(5, 5), sticky="nsew")
        self.encoded_image = None
        tk.Button(self, text="Сокрыть строку", font=("Arial", 25), command=lambda:
        encode_string(string_entry.get(), self.image_path)).grid(row=3, column=0, columnspan=2, padx=(10, 10),
                                                                 pady=(5, 5), sticky="nsew")

        def choose_image():
            file_path = filedialog.askopenfilename(title="Выберите исходное изображение",
                                                   filetypes=(("Изображения BMP", "*.bmp"), ("Все файлы", "*.*")))
            if file_path and fullmatch(r".*\.bmp$", file_path):
                self.image_path = file_path
                image_label2["text"] = file_path.split('/')[-1]
            else:
                showerror("Ошибка", "Неверный формат файла!")

        def encode_string(string: str, file_path: str):
            if file_path:
                flag, encoded_image = encode(Image.open(file_path), string)
                if not flag:
                    showerror("Ошибка", "Текст слишком длинный для изображения!")
                else:
                    self.encoded_image = encoded_image
                    save_path = filedialog.asksaveasfilename(title="Сохранить как...", defaultextension=".bmp",
                                                             filetypes=[("Изображения BMP", "*.bmp")])
                    if save_path:
                        self.encoded_image.save(save_path)
                    else:
                        showerror("Ошибка", "Сначала выберите изображение!")
            else:
                showerror("Ошибка", "Сначала выберите изображение!")

        def open_image():
            if self.image_path:
                subprocess.run(["xdg-open", self.image_path], check=True)
            else:
                showerror("Ошибка", "Сначала выберите изображение!")


class DecodeFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        for row in range(4):
            self.grid_rowconfigure(row, weight=1)
        for col in range(2):
            self.grid_columnconfigure(col, weight=1)

        self.image_path = ""
        tk.Button(self, text="Выбрать изображение", font=("Arial", 25), command=lambda:
        choose_image()).grid(row=0, column=0, columnspan=2, padx=(10, 10), pady=(10, 5), sticky="nsew")
        image_label1 = tk.Label(self, text="Изображение: ", font=("Arial", 25))
        image_label1.grid(row=1, column=0, padx=(10, 5), pady=(5, 5), sticky="nsew")
        image_label2 = tk.Label(self, text="", font=("Arial", 25, "underline"), cursor="hand2", fg="blue")
        image_label2.grid(row=1, column=1, padx=(5, 10), pady=(5, 5), sticky="nsew")
        image_label2.bind("<Button-1>", lambda e: open_image())
        tk.Button(self, text="Извлечь строку", font=("Arial", 25), command=lambda:
        decode_string(self.image_path)).grid(row=2, column=0, columnspan=2, padx=(10, 10), pady=(5, 5), sticky="nsew")
        tk.Label(self, text="Извлеченная строка: ", font=("Arial", 25)).grid(row=3, column=0, padx=(10, 5),
                                                                             pady=(5, 10), sticky="nsew")
        string_entry = tk.Entry(self, font=("Arial", 25), width=15)
        string_entry.grid(row=3, column=1, padx=(5, 10), pady=(5, 10), sticky="nsew")

        def choose_image():
            file_path = filedialog.askopenfilename(title="Выберите исходное изображение",
                                                   filetypes=(("Изображения BMP", "*.bmp"), ("Все файлы", "*.*")))
            image_label2["text"] = file_path.split('/')[-1]
            self.image_path = file_path

        def decode_string(file_path: str):
            if file_path:
                decoded_string = decode(Image.open(file_path))
                string_entry.delete(0, tk.END)
                string_entry.insert(0, decoded_string)
            else:
                showerror("Ошибка", "Сначала выберите изображение!")

        def open_image():
            if self.image_path:
                subprocess.run(["xdg-open", self.image_path], check=True)
            else:
                showerror("Ошибка", "Сначала выберите изображение!")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppGUI(root)
    root.mainloop()
