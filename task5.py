import uuid
from collections import deque

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.id = str(uuid.uuid4())


def build_heap_tree(heap, index=0):
    if index >= len(heap):
        return None
    node = Node(heap[index])
    node.left = build_heap_tree(heap, 2 * index + 1)
    node.right = build_heap_tree(heap, 2 * index + 2)
    return node


def _step_color(step, total):
    """Інтерполяція від темно-синього (#000064) до світло-блакитного (#aad4f5)."""
    ratio = step / max(total - 1, 1)
    r = int(0 + ratio * 170)
    g = int(0 + ratio * 212)
    b = int(100 + ratio * 145)
    return f"#{r:02x}{g:02x}{b:02x}"


def dfs_iterative(root):
    """Обхід у глибину без рекурсії — використовує стек."""
    if not root:
        return []
    stack, order = [root], []
    while stack:
        node = stack.pop()
        order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return order


def bfs_iterative(root):
    """Обхід у ширину без рекурсії — використовує чергу."""
    if not root:
        return []
    queue, order = deque([root]), []
    while queue:
        node = queue.popleft()
        order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return order


def _add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            _add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            _add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_traversal(root, traversal_order, title):
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    tree = _add_edges(tree, root, pos)

    n = len(traversal_order)
    color_map = {node.id: _step_color(i, n) for i, node in enumerate(traversal_order)}
    colors = [color_map[nid] for nid in tree.nodes()]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(
        tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors
    )
    plt.show()


def run_task5():
    print("=== Завдання 5: Візуалізація обходів дерева ===\n")

    heap = [15, 10, 8, 7, 6, 4, 3, 2, 1]

    root_dfs = build_heap_tree(heap)
    dfs_order = dfs_iterative(root_dfs)
    print("DFS порядок:", [n.val for n in dfs_order])
    draw_traversal(
        root_dfs, dfs_order, "DFS (обхід у глибину) — від темного до світлого"
    )

    root_bfs = build_heap_tree(heap)
    bfs_order = bfs_iterative(root_bfs)
    print("BFS порядок:", [n.val for n in bfs_order])
    draw_traversal(
        root_bfs, bfs_order, "BFS (обхід у ширину) — від темного до світлого"
    )
