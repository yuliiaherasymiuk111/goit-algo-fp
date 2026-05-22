# Завдання 4
# Візуалізація бінарної купи

import heapq
import uuid

import networkx as nx
import matplotlib.pyplot as plt


# клас вузла дерева
class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.id = str(uuid.uuid4())


# побудова дерева з heap
def build_heap_tree(heap, index=0):
    if index >= len(heap):
        return None

    node = Node(heap[index])

    node.left = build_heap_tree(heap, 2 * index + 1)
    node.right = build_heap_tree(heap, 2 * index + 2)

    return node


# додавання вузлів у граф
def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)

            left_x = x - 1 / (2 ** layer)
            pos[node.left.id] = (left_x, y - 1)

            add_edges(
                graph,
                node.left,
                pos,
                left_x,
                y - 1,
                layer + 1
            )

        if node.right:
            graph.add_edge(node.id, node.right.id)

            right_x = x + 1 / (2 ** layer)
            pos[node.right.id] = (right_x, y - 1)

            add_edges(
                graph,
                node.right,
                pos,
                right_x,
                y - 1,
                layer + 1
            )

    return graph


# функція малювання дерева
def draw_tree(tree_root):
    graph = nx.DiGraph()

    positions = {tree_root.id: (0, 0)}

    graph = add_edges(graph, tree_root, positions)

    labels = {}

    for node in graph.nodes(data=True):
        labels[node[0]] = node[1]["label"]

    plt.figure(figsize=(8, 5))

    nx.draw(
        graph,
        pos=positions,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color="skyblue"
    )

    plt.title("Бінарна купа")
    plt.show()


if __name__ == "__main__":
    print("Task 4. Візуалізація heap")

    numbers = [15, 10, 20, 17, 8, 25, 5]

    # створення heap
    heapq.heapify(numbers)

    print("Heap:")
    print(numbers)

    # побудова дерева
    root = build_heap_tree(numbers)

    # візуалізація
    draw_tree(root)