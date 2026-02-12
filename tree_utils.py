class BinTree:
    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right

class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, e):
        self.items.append(e)
    def dequeue(self):
        return self.items.pop(0) if not self.isempty() else None
    def isempty(self):
        return len(self.items) == 0

def display_tree(node, prefix="", is_left=True):
    if node is None: return
    if node.right:
        display_tree(node.right, prefix + ("│   " if is_left else "    "), False)
    print(prefix + ("└── " if is_left else "┌── ") + str(node.key))
    if node.left:
        display_tree(node.left, prefix + ("    " if is_left else "│   "), True)
