class Node:
    def __init__(self, book):
        self.book = book
        self.next = None


class Library:
    def __init__(self):
        self.head = None

    def insert_beginning(self, book):
        new_node = Node(book)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, book):
        new_node = Node(book)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def delete_beginning(self):
        if self.head is None:
            print("Library is empty.")
            return

        self.head = self.head.next

    def display(self):
        if self.head is None:
            print("Library is empty.")
            return

        temp = self.head
        while temp:
            print(temp.book)
            temp = temp.next


library = Library()

library.insert_beginning("Python")
library.insert_beginning("Java")
library.insert_end("C++")
library.insert_end("Data Structures")

print("Library:")
library.display()

library.delete_beginning()

print("\nAfter deletion:")
library.display()
