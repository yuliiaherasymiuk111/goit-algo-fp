# Task 6. Жадібний алгоритм та динамічне програмування


# список страв
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


# жадібний алгоритм
def greedy_algorithm(items, budget):

    # сортування по калоріях на одиницю вартості
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True
    )

    selected_items = []

    total_cost = 0
    total_calories = 0

    for name, info in sorted_items:

        if total_cost + info["cost"] <= budget:

            selected_items.append(name)

            total_cost += info["cost"]

            total_calories += info["calories"]

    return selected_items, total_cost, total_calories


# динамічне програмування
def dynamic_programming(items, budget):

    item_list = list(items.items())

    n = len(item_list)

    # таблиця DP
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # заповнення таблиці
    for i in range(1, n + 1):

        name, info = item_list[i - 1]

        cost = info["cost"]
        calories = info["calories"]

        for b in range(budget + 1):

            if cost <= b:

                dp[i][b] = max(
                    dp[i - 1][b],
                    dp[i - 1][b - cost] + calories
                )

            else:
                dp[i][b] = dp[i - 1][b]

    # відновлення вибраних страв
    selected_items = []

    b = budget

    for i in range(n, 0, -1):

        if dp[i][b] != dp[i - 1][b]:

            name, info = item_list[i - 1]

            selected_items.append(name)

            b -= info["cost"]

    selected_items.reverse()

    total_cost = sum(items[item]["cost"] for item in selected_items)

    total_calories = sum(items[item]["calories"] for item in selected_items)

    return selected_items, total_cost, total_calories


if __name__ == "__main__":

    print("Task 6. Вибір їжі")

    budget = 100

    print()
    print(f"Бюджет: {budget}")

    # greedy
    greedy_result = greedy_algorithm(items, budget)

    print()
    print("Жадібний алгоритм:")
    print("Страви:", greedy_result[0])
    print("Вартість:", greedy_result[1])
    print("Калорії:", greedy_result[2])

    # dynamic programming
    dp_result = dynamic_programming(items, budget)

    print()
    print("Динамічне програмування:")
    print("Страви:", dp_result[0])
    print("Вартість:", dp_result[1])
    print("Калорії:", dp_result[2])