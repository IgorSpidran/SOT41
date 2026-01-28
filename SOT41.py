import tkinter as tk
from tkinter import messagebox
from gui import create_main_window
from enter_params import open_parameter_window

parameters = []  # список всіх параметрів
current_values = {"a": None, "r": None}  # останні введені значення

# Основне вікно
root = tk.Tk()
root.state('zoomed')  # на весь екран

# Лейбл для відображення поточних значень a і r
current_label = tk.Label(root, text="Поточна сторона квадрата a = None\nПоточний радіус зони r = None",
                         bg="#e6f2ff", font=("Arial", 14, "bold"), justify="center")
current_label.pack(pady=20)

# Функція для оновлення лейблу
def update_current_label(a, r):
    current_label.config(text=f"Поточна сторона квадрата a = {a}\nПоточний радіус зони r = {r}")

# Функції для кнопок
def enter_parameters_button():
    open_parameter_window(root, parameters, current_values, update_current_label)

def compare_characteristics():
    if len(parameters) < 2:
        messagebox.showwarning("Помилка", "Потрібно хоча б 2 набори параметрів для порівняння!")
        return
    comparison = f"Порівняння: {parameters[0]} та {parameters[1]}"
    messagebox.showinfo("Порівняння характеристик", comparison)

def view_characteristics():
    if not parameters:
        messagebox.showinfo("Характеристики", "Параметри ще не введені")
    else:
        all_params = "\n".join([f"{i+1}: a={p[0]}, r={p[1]}" for i, p in enumerate(parameters)])
        messagebox.showinfo("Характеристики", all_params)

def exit_app():
    root.destroy()

# Створюємо GUI
create_main_window(root, enter_parameters_button, compare_characteristics, view_characteristics, exit_app)

root.mainloop()
