import tkinter as tk

def create_main_window(root, enter_callback, compare_callback, view_callback, exit_callback):
    root.title("Додаток SOT41 для порівняння характеристик")
    root.configure(bg="#e6f2ff")  # фон головного вікна

    # Центрована рамка для кнопок
    frame = tk.Frame(root, bg="#cce6ff", bd=3, relief="ridge", padx=20, pady=20)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    buttons = [
        ("Введення параметрів", enter_callback),
        ("Порівняння характеристик", compare_callback),
        ("Характеристики окремих заповнень", view_callback),
        ("Вихід", exit_callback)
    ]

    for text, command in buttons:
        btn = tk.Button(frame, text=text, command=command,
                        width=35, height=2, bg="#4caf50", fg="white",
                        font=("Arial", 14, "bold"), activebackground="#45a049")
        btn.pack(pady=15)

    # Hover ефект
    def on_enter(e):
        e.widget['bg'] = "#45a049"
    def on_leave(e):
        e.widget['bg'] = "#4caf50"

    for child in frame.winfo_children():
        child.bind("<Enter>", on_enter)
        child.bind("<Leave>", on_leave)
