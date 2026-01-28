import tkinter as tk
from gui import create_main_window
from enter_params import open_parameter_window
from compare_logic import open_compare_window  # імпортуємо логіку другої кнопки

parameters = []
current_values = {"a": None, "r": None}

root = tk.Tk()
root.state('zoomed')

# Лейбл для поточних значень
current_label = tk.Label(root, text="Поточна сторона квадрата a = None\nПоточний радіус зони r = None",
                         bg="#e6f2ff", font=("Arial", 14, "bold"), justify="center")
current_label.pack(pady=20)

def update_current_label(a, r):
    current_label.config(text=f"Поточна сторона квадрата a = {a}\nПоточний радіус зони r = {r}")

def enter_parameters_button():
    open_parameter_window(root, parameters, current_values, update_current_label)

def compare_characteristics_button():
    open_compare_window(root, current_values)  # виклик логіки з іншого файлу

def view_characteristics():
    if not parameters:
        messagebox.showinfo("Характеристики", "Параметри ще не введені")
    else:
        all_params = "\n".join([f"a={p[0]}, r={p[1]}" for p in parameters])
        messagebox.showinfo("Характеристики", all_params)

def exit_app():
    root.destroy()

create_main_window(root, enter_parameters_button, compare_characteristics_button, view_characteristics, exit_app)

root.mainloop()
