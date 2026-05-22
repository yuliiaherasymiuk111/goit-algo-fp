import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


# клас вузла дерева
class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


# додавання ребер у граф
def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            left_x = x - 1 / 2 ** layer
            pos[node.left.id] = (left_x, y - 1)
            add_edges(graph, node.left, pos, left_x, y - 1, layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            right_x = x + 1 / 2 ** layer
            pos[node.right.id] = (right_x, y - 1)
            add_edges(graph, node.right, pos, right_x, y - 1, layer + 1)

    return graph


# малювання дерева
def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}

    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))

    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors
    )

    plt.show()


# DFS обхід
def dfs(node, visited, colors):
    if node is None:
        return

    visited.append(node)

    node.color = colors[len(visited) - 1]

    dfs(node.left, visited, colors)
    dfs(node.right, visited, colors)


# BFS обхід
def bfs(root, colors):
    queue = deque([root])

    visited = []

    while queue:
        node = queue.popleft()

        visited.append(node)

        node.color = colors[len(visited) - 1]

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)


# створення кольорів
def generate_colors(count):
    colors = []

    for i in range(count):
        value = hex(50 + i * 20)[2:]

        if len(value) == 1:
            value = "0" + value

        colors.append(f"#00{value}ff")

    return colors


if __name__ == "__main__":
    print("Task 5. DFS та BFS")

    # створення дерева
    root = Node(0)

    root.left = Node(4)
    root.right = Node(1)

    root.left.left = Node(5)
    root.left.right = Node(10)

    root.right.left = Node(3)

    # DFS
    print("DFS обхід")

    dfs_colors = generate_colors(6)

    visited_nodes = []

    dfs(root, visited_nodes, dfs_colors)

    draw_tree(root)

    # повертаємо стандартний колір
    root.color = "skyblue"
    root.left.color = "skyblue"
    root.right.color = "skyblue"
    root.left.left.color = "skyblue"
    root.left.right.color = "skyblue"
    root.right.left.color = "skyblue"

    # BFS
    print("BFS обхід")

    bfs_colors = generate_colors(6)

    bfs(root, bfs_colors)

    draw_tree(root)