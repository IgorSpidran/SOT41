import tkinter as tk
from tkinter import messagebox
from gui import create_main_window  # імпортуємо оформлення

parameters = []  # список для збереження параметрів


def enter_parameters():
    param_window = tk.Toplevel(root)
    param_window.title("Введення параметрів")
    param_window.geometry("400x250")
    param_window.configure(bg="#f0f8ff")

    tk.Label(param_window, text="Введіть параметри:", bg="#f0f8ff", font=("Arial", 12, "bold")).pack(pady=10)
    entry1 = tk.Entry(param_window, font=("Arial", 12))
    entry1.pack(pady=5, ipadx=10, ipady=5)
    entry2 = tk.Entry(param_window, font=("Arial", 12))
    entry2.pack(pady=5, ipadx=10, ipady=5)

    def save_params():
        parameters.append((entry1.get(), entry2.get()))
        messagebox.showinfo("Збережено", f"Параметри збережено: {entry1.get()}, {entry2.get()}")
        param_window.destroy()

    tk.Button(param_window, text="Зберегти", command=save_params, bg="#4caf50", fg="white",
              font=("Arial", 12, "bold")).pack(pady=15, ipadx=10, ipady=5)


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
        all_params = "\n".join([f"{i + 1}: {p}" for i, p in enumerate(parameters)])
        messagebox.showinfo("Характеристики", all_params)


def exit_app():
    root.destroy()


# Основне вікно
root = tk.Tk()
root.state('zoomed')  # на весь екран

create_main_window(root, enter_parameters, compare_characteristics, view_characteristics, exit_app)

root.mainloop()
