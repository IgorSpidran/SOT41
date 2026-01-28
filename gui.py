import tkinter as tk


def create_main_window(root, enter_callback, compare_callback, view_callback, exit_callback):
    root.title("Додаток SOT41 для порівняння характеристик")
    root.configure(bg="#e6f2ff")

    frame = tk.Frame(root, bg="#cce6ff", bd=2, relief="groove")
    frame.place(relx=0.5, rely=0.5, anchor="center")  # по центру екрану

    buttons = [
        ("Введення параметрів", enter_callback),
        ("Порівняння характеристик", compare_callback),
        ("Характеристики окремих заповнень", view_callback),
        ("Вихід", exit_callback)
    ]

    for text, command in buttons:
        tk.Button(frame, text=text, command=command, width=35, height=2, bg="#4caf50", fg="white",
                  font=("Arial", 14, "bold")).pack(pady=15)
