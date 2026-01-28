import tkinter as tk
from tkinter import messagebox


def open_parameter_window(root, parameters, current_values, update_label_callback):
    """
    Відкриває вікно для введення параметрів a і r.
    - parameters: список для збереження всіх наборів параметрів
    - current_values: словник для поточного a і r
    - update_label_callback: функція для оновлення лейблу на головному вікні
    """
    param_window = tk.Toplevel(root)
    param_window.title("Введення параметрів")
    param_window.geometry("400x250")
    param_window.configure(bg="#f0f8ff")

    tk.Label(param_window, text="Введіть нові параметри:", bg="#f0f8ff", font=("Arial", 12)).pack(pady=10)

    entry_a = tk.Entry(param_window, font=("Arial", 12))
    entry_a.pack(pady=5, ipadx=10, ipady=5)

    entry_r = tk.Entry(param_window, font=("Arial", 12))
    entry_r.pack(pady=5, ipadx=10, ipady=5)

    def save_params():
        a_value = entry_a.get()
        r_value = entry_r.get()
        if not a_value or not r_value:
            messagebox.showwarning("Помилка", "Будь ласка, введіть обидва параметри!")
            return
        parameters.clear()  # видаляємо старі параметри
        parameters.append((a_value, r_value))  # зберігаємо нові
        current_values["a"] = a_value
        current_values["r"] = r_value
        update_label_callback(a_value, r_value)
        messagebox.showinfo("Збережено", f"Параметри збережено: a={a_value}, r={r_value}")
        param_window.destroy()

    tk.Button(param_window, text="Зберегти", command=save_params, bg="#4caf50", fg="white",
              font=("Arial", 12, "bold")).pack(pady=15, ipadx=10, ipady=5)
