# Завдання 2
# Візуалізація фрактала "дерево Піфагора" за допомогою рекурсії

import turtle


def draw_pythagoras_tree(branch_length, level):
    # якщо рівень рекурсії закінчився, зупиняємо малювання
    if level == 0:
        return

    # малюємо основну гілку
    turtle.forward(branch_length)

    # ліва гілка
    turtle.left(45)
    draw_pythagoras_tree(branch_length * 0.7, level - 1)

    # права гілка
    turtle.right(90)
    draw_pythagoras_tree(branch_length * 0.7, level - 1)

    # повертаємо черепашку назад у попереднє положення
    turtle.left(45)
    turtle.backward(branch_length)


def main():
    print("Task 2. Дерево Піфагора")

    level = int(input("Введіть рівень рекурсії, наприклад 5 або 7: "))

    screen = turtle.Screen()
    screen.title("Pythagoras Tree")

    turtle.speed(0)
    turtle.left(90)
    turtle.penup()
    turtle.goto(0, -250)
    turtle.pendown()

    draw_pythagoras_tree(100, level)

    turtle.done()


if __name__ == "__main__":
    main()