import matplotlib.pyplot as plt
import numpy as np

# Аналітичні ймовірності (кількість комбінацій / 36)
ANALYTICAL = {
    s: c / 36 for s, c in zip(range(2, 13), [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1])
}


def simulate_dice(n=1_000_000):
    """Симулює n кидків двох кубиків і повертає ймовірності кожної суми."""
    rolls = np.random.randint(1, 7, size=(n, 2)).sum(axis=1)
    counts = np.bincount(rolls, minlength=13)
    return {s: counts[s] / n for s in range(2, 13)}


def run_task7():
    print("=== Завдання 7: Монте-Карло — кидання двох кубиків ===\n")

    n = 1_000_000
    simulated = simulate_dice(n)

    print(f"Симуляція: {n:,} кидків\n")
    print(f"{'Сума':>5} | {'Монте-Карло':>12} | {'Аналітично':>12} | {'Різниця':>10}")
    print("-" * 50)
    for s in range(2, 13):
        mc = simulated[s]
        an = ANALYTICAL[s]
        print(
            f"{s:>5} | {mc * 100:>10.2f}% | {an * 100:>10.2f}% | {abs(mc - an) * 100:>8.4f}%"
        )

    # Графік порівняння
    sums = list(range(2, 13))
    mc_vals = [simulated[s] * 100 for s in sums]
    an_vals = [ANALYTICAL[s] * 100 for s in sums]
    x = np.arange(len(sums))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(x - width / 2, mc_vals, width, label="Монте-Карло", color="steelblue")
    ax.bar(x + width / 2, an_vals, width, label="Аналітично", color="orange", alpha=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.set_xlabel("Сума двох кубиків")
    ax.set_ylabel("Імовірність (%)")
    ax.set_title(f"Ймовірності сум при киданні двох кубиків (n={n:,})")
    ax.legend()
    plt.tight_layout()
    plt.show()
