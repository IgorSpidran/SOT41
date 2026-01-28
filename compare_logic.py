import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import math

def open_compare_window(root, current_values):
    """
    Сравнение характеристик по формуле из инструкции SOT41.EXE
    """
    if current_values["a"] is None or current_values["r"] is None:
        messagebox.showwarning("Помилка", "Параметри не введені!")
        return

    try:
        a = float(current_values["a"])
        r = float(current_values["r"])
    except ValueError:
        messagebox.showerror("Помилка", "Параметри повинні бути числами!")
        return

    # Площадь квадрата
    S_square = a**2

    # --------------------
    # 1. Квадраты
    # S = N * r^2 / 2 => N = 2 * S_coverage / r^2
    n_side_square = int(a // r)
    N_square = n_side_square * n_side_square
    S_coverage_square = N_square * r**2 / 2
    mismatch_square = (S_square - S_coverage_square) / S_square * 100

    # --------------------
    # 2. Круги (непересекающиеся)
    S_circle = math.pi * r**2
    N_circle = int(S_square / S_circle)
    S_coverage_circle = N_circle * S_circle
    mismatch_circle = (S_square - S_coverage_circle) / S_square * 100

    # --------------------
    # 3. Пересекающиеся круги
    # S = n1*n2*pi*r^2 - 2*r^2*(pi/6 - sqrt(3)/4)*(3*n1*(n2-1) + n1 - 2*n2)
    n1 = int(a // (2*r))
    n2 = int(a // (2*r))
    S_circle_overlap = n1 * n2 * S_circle - 2 * r**2 * (math.pi/6 - math.sqrt(3)/4) * (3*n1*(n2-1) + n1 - 2*n2)
    N_circle_overlap = n1 * n2  # можно для графика показать просто число по сетке
    mismatch_circle_overlap = (S_square - S_circle_overlap) / S_square * 100

    # --------------------
    # 4. Треугольники
    # S = 2*n1*n2*r^2*3*sqrt(3)/4
    n1_tri = int(a // r)
    n2_tri = int(a // r)
    S_triangle = 2 * n1_tri * n2_tri * r**2 * (3*math.sqrt(3)/4)
    N_triangle = n1_tri * n2_tri * 2  # количество треугольников в сетке
    mismatch_triangle = (S_square - S_triangle) / S_square * 100

    # --------------------
    # 5. Шестигранники
    # S = N * r * 3*sqrt(3)/2 => N = S_coverage / (r*3*sqrt(3)/2)
    S_hex_per = r * 3 * math.sqrt(3)/2
    N_hex = int(S_square / S_hex_per)
    S_coverage_hex = N_hex * S_hex_per
    mismatch_hex = (S_square - S_coverage_hex) / S_square * 100

    # --------------------
    # Данные для графиков
    zones_names = ["Шестигранники", "Круги", "Перетини кругів", "Квадрати", "Трикутники"]
    colors = ["blue", "red", "green", "brown", "cyan"]
    quantity_zones = [N_hex, N_circle, N_circle_overlap, N_square, N_triangle]
    coverage_areas = [S_coverage_hex, S_coverage_circle, S_circle_overlap, S_coverage_square, S_triangle]
    mismatch_percent = [mismatch_hex, mismatch_circle, mismatch_circle_overlap, mismatch_square, mismatch_triangle]

    # Создаём окно с графиками
    compare_window = tk.Toplevel(root)
    compare_window.title("Порівняння характеристик")
    compare_window.geometry("1200x700")  # достаточно ширины для легенды

    # Подготовка легенды
    legend_elements = [Patch(facecolor=colors[i],
                             label=f"{zones_names[i]}: {quantity_zones[i]} зон, площа покриття={coverage_areas[i]:.0f}, несвідпад={mismatch_percent[i]:.1f}%")
                       for i in range(len(zones_names))]

    # Графики
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7))

    # 1-й график: количество зон
    ax1.bar(zones_names, quantity_zones, color=colors)
    ax1.set_title("Порівняння по кількості зон")
    ax1.set_ylabel("Кількість зон")
    ax1.legend(handles=legend_elements, loc='center left', bbox_to_anchor=(1, 0.5))

    # 2-й график: площадь покрытия
    ax2.bar(zones_names, coverage_areas, color=colors)
    ax2.set_title("Порівняння по площі покриття")
    ax2.set_ylabel("Площа покриття")
    ax2.legend(handles=legend_elements, loc='center left', bbox_to_anchor=(1, 0.5))

    plt.tight_layout()
    plt.show()
