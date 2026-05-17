import heapq
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt

import uuid

class Node:
  def __init__(self, key, color="skyblue"):
    self.left = None
    self.right = None
    self.val = key
    self.color = color # Додатковий аргумент для зберігання кольору вузла
    self.id = str(uuid.uuid4()) # Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
  if node is not None:
    graph.add_node(node.id, color=node.color, label=node.val) # Використання id та збереження значення вузла
    if node.left:
      graph.add_edge(node.id, node.left.id)
      l = x - 1 / 2 ** layer
      pos[node.left.id] = (l, y - 1)
      l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
    if node.right:
      graph.add_edge(node.id, node.right.id)
      r = x + 1 / 2 ** layer
      pos[node.right.id] = (r, y - 1)
      r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
  return graph


def draw_tree(tree_root: Node):
  tree = nx.DiGraph()
  pos = {tree_root.id: (0, 0)}
  tree = add_edges(tree, tree_root, pos)

  colors = [node[1]['color'] for node in tree.nodes(data=True)]
  labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)} # Використовуйте значення вузла для міток

  plt.figure(figsize=(8, 5))
  nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
  plt.show()


def build_heap_tree(values_list: list[int]):
    heap = values_list.copy()
    heapq.heapify(heap)
    n = len(heap)
    print(f"Heap: {heap}")

    # Convert the heap array as a linked Node tree.
    nodes = [Node(v) for v in heap]
    for i in range(n):
        left_node, right_node = 2 * i + 1, 2 * i + 2
        if left_node < n:
            nodes[i].left = nodes[left_node]
        if right_node < n:
            nodes[i].right = nodes[right_node]
    return nodes[0]


def blue_gradient(t: float) -> str:
    t = max(0.0, min(1.0, t))

    dark  = (0x0A, 0x2A, 0x5C)
    light = (0xCF, 0xE6, 0xF7)

    # linear interpolation channel by channel
    r = round(dark[0] + (light[0] - dark[0]) * t)
    g = round(dark[1] + (light[1] - dark[1]) * t)
    b = round(dark[2] + (light[2] - dark[2]) * t)
    return f"#{r:02x}{g:02x}{b:02x}"

def dfs_stack(root: Node, length: int):
    if root is None:
        return

    stack = [root]
    gradient = 0.0
    while stack:
        node = stack.pop()

        node.color = blue_gradient(gradient)
        gradient = gradient + 1.0 / length

        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)


def bfs_queue(root: Node, length: int):
    if root is None:
        return

    queue = deque([root])
    gradient = 0.0
    while queue:
        node = queue.popleft()
        node.color = blue_gradient(gradient)
        gradient = gradient + 1.0 / length
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)



if __name__ == '__main__':
    values = [30, 1, 5, 7, 20, 11, 3, 15, 25, 10, 14]
    heap_root = build_heap_tree(values)
    dfs_stack(heap_root, len(values))
    draw_tree(heap_root)

    heap_root = build_heap_tree(values)
    bfs_queue(heap_root, len(values))
    draw_tree(heap_root)
