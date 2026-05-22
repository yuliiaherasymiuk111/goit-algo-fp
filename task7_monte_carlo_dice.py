# Task 7. Метод Монте-Карло для гральних кубиків

import random


# функція симуляції
def monte_carlo_simulation(num_experiments):

    # словник для підрахунку сум
    results = {}

    # можливі суми від 2 до 12
    for i in range(2, 13):
        results[i] = 0

    # симуляція кидків
    for _ in range(num_experiments):

        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        total = dice1 + dice2

        results[total] += 1

    # обчислення ймовірностей
    probabilities = {}

    for total, count in results.items():

        probabilities[total] = (count / num_experiments) * 100

    return probabilities


# виведення таблиці
def print_results(probabilities):

    print()
    print("Сума | Ймовірність")

    for total, probability in probabilities.items():

        print(f"{total:4} | {probability:.2f}%")


if __name__ == "__main__":

    print("Task 7. Метод Монте-Карло")

    experiments = 100000

    probabilities = monte_carlo_simulation(experiments)

    print()
    print(f"Кількість експериментів: {experiments}")

    print_results(probabilities)