import tkinter as tk
from tkinter import messagebox


# Функції для кнопок
def enter_parameters():
    param_window = tk.Toplevel(root)
    param_window.title("Введення параметрів")

    tk.Label(param_window, text="Введіть параметри:").pack(pady=5)
    entry1 = tk.Entry(param_window)
    entry1.pack(pady=5)
    entry2 = tk.Entry(param_window)
    entry2.pack(pady=5)

    def save_params():
        parameters.append((entry1.get(), entry2.get()))
        messagebox.showinfo("Збережено", f"Параметри збережено: {entry1.get()}, {entry2.get()}")
        param_window.destroy()

    tk.Button(param_window, text="Зберегти", command=save_params).pack(pady=5)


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
root.title("Додаток для порівняння характеристик")
root.geometry("300x300")

parameters = []  # Список для збереження параметрів

# Кнопки
tk.Button(root, text="Введення параметрів", command=enter_parameters, width=30).pack(pady=10)
tk.Button(root, text="Порівняння характеристик", command=compare_characteristics, width=30).pack(pady=10)
tk.Button(root, text="Характеристики окремих заповнень", command=view_characteristics, width=30).pack(pady=10)
tk.Button(root, text="Вихід", command=exit_app, width=30).pack(pady=10)

root.mainloop()
