import numpy as np
import matplotlib.pyplot as plt


def _draw_branch(ax, x, y, angle_deg, length, depth, max_depth):
    if depth == 0:
        return

    x_end = x + length * np.cos(np.radians(angle_deg))
    y_end = y + length * np.sin(np.radians(angle_deg))

    # Темніший колір і товща лінія для нижніх рівнів
    color = plt.cm.YlGn(depth / max_depth)
    ax.plot([x, x_end], [y, y_end], color=color, linewidth=depth * 0.6)

    new_len = length * np.sqrt(2) / 2
    _draw_branch(ax, x_end, y_end, angle_deg + 45, new_len, depth - 1, max_depth)
    _draw_branch(ax, x_end, y_end, angle_deg - 45, new_len, depth - 1, max_depth)


def run_task2():
    print("=== Завдання 2: Дерево Піфагора ===\n")
    try:
        level = int(input("Введіть рівень рекурсії (рекомендовано 5–12): "))
        level = max(1, min(level, 15))
    except ValueError:
        level = 7
        print(f"Некоректне значення. Використовується рівень за замовчуванням: {level}")

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Дерево Піфагора (рівень рекурсії: {level})")

    # Стовбур росте вертикально вгору (кут 90°)
    _draw_branch(ax, x=0, y=0, angle_deg=90, length=1.0, depth=level, max_depth=level)

    plt.tight_layout()
    plt.show()
    print(f"Дерево намальовано з рівнем рекурсії {level}.")
