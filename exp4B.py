class Node:
    def __init__(self, book):
        self.book = book
        self.left = None
        self.right = None


class Library:
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.book, end=" ")
            self.inorder(root.right)

    def preorder(self, root):
        if root:
            print(root.book, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.book, end=" ")


root = Node("Python")
root.left = Node("C")
root.right = Node("Java")
root.left.left = Node("HTML")
root.left.right = Node("CSS")
root.right.left = Node("C++")

library = Library()

print("Inorder:")
library.inorder(root)

print("\nPreorder:")
library.preorder(root)

print("\nPostorder:")
library.postorder(root)
