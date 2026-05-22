# Завдання 3
# Алгоритм Дейкстри для пошуку найкоротшого шляху

import heapq


# функція алгоритму Дейкстри
def dijkstra(graph, start):
    # словник для збереження найкоротших відстаней
    distances = {}

    # спочатку всі вершини мають нескінченну відстань
    for vertex in graph:
        distances[vertex] = float("inf")

    # стартова вершина має відстань 0
    distances[start] = 0

    # пріоритетна черга
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # якщо знайшли коротший шлях раніше
        if current_distance > distances[current_vertex]:
            continue

        # перевірка сусідів
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            # якщо шлях коротший — оновлюємо
            if distance < distances[neighbor]:
                distances[neighbor] = distance

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances


if __name__ == "__main__":
    print("Task 3. Алгоритм Дейкстри")

    # граф у вигляді словника
    graph = {
        "A": {"B": 5, "C": 10},
        "B": {"A": 5, "D": 3},
        "C": {"A": 10, "D": 2},
        "D": {"B": 3, "C": 2, "E": 4},
        "E": {"D": 4}
    }

    start_vertex = "A"

    result = dijkstra(graph, start_vertex)

    print()
    print(f"Найкоротші шляхи від вершини {start_vertex}:")

    for vertex, distance in result.items():
        print(f"{vertex}: {distance}")