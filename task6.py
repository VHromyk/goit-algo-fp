ITEMS = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    """Жадібний вибір за спаданням співвідношення калорії/вартість."""
    ranked = sorted(
        items.items(), key=lambda x: x[1]["calories"] / x[1]["cost"], reverse=True
    )
    selected, total_cost, total_calories = [], 0, 0
    for name, data in ranked:
        if total_cost + data["cost"] <= budget:
            selected.append(name)
            total_cost += data["cost"]
            total_calories += data["calories"]
    return selected, total_calories, total_cost


def dynamic_programming(items, budget):
    """0/1 рюкзак — мінімізує кількість страв, максимізуючи калорії."""
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    calories = [items[n]["calories"] for n in names]
    n = len(names)

    # dp[i][w] = максимальна калорійність при використанні перших i страв і бюджеті w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if costs[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - costs[i - 1]] + calories[i - 1])

    # Відновлення обраних страв
    selected, w = [], budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(names[i - 1])
            w -= costs[i - 1]

    total_cost = sum(items[s]["cost"] for s in selected)
    return selected, dp[n][budget], total_cost


def run_task6():
    print("=== Завдання 6: Жадібний алгоритм vs Динамічне програмування ===\n")

    budget = 100
    print(f"Бюджет: {budget} грн\n")

    g_items, g_cal, g_cost = greedy_algorithm(ITEMS, budget)
    print("Жадібний алгоритм:")
    print(f"  Страви:    {g_items}")
    print(f"  Калорії:   {g_cal}")
    print(f"  Витрачено: {g_cost} грн")

    dp_items, dp_cal, dp_cost = dynamic_programming(ITEMS, budget)
    print("\nДинамічне програмування:")
    print(f"  Страви:    {dp_items}")
    print(f"  Калорії:   {dp_cal}")
    print(f"  Витрачено: {dp_cost} грн")
