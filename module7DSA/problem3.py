class Node:
    def __init__(self, key):
        self.data = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # INSERT
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)

        if key < node.data:
            node.left = self._insert(node.left, key)
        elif key > node.data:
            node.right = self._insert(node.right, key)

        return node  # ignore duplicates

    # SEARCH
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False

        if node.data == key:
            return True

        if key < node.data:
            return self._search(node.left, key)

        return self._search(node.right, key)

    # INORDER
    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.data)
            self._inorder(node.right, result)

    # DELETE
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.data:
            node.left = self._delete(node.left, key)

        elif key > node.data:
            node.right = self._delete(node.right, key)

        else:
            # Case 1 & 2
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            # Case 3
            successor = self._min_value_node(node.right)
            node.data = successor.data
            node.right = self._delete(node.right, successor.data)

        return node

    def _min_value_node(self, node):
        current = node

        while current.left:
            current = current.left

        return current


if __name__ == "__main__":
    bst = BST()

    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)

    print(bst.inorder())      # Line A
    print(bst.search(35))     # Line B
    print(bst.search(99))     # Line C

    bst.delete(20)            # leaf
    bst.delete(40)            # two children

    print(bst.inorder())      # Line D