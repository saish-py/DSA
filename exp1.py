class BookStack:
    def __init__(self):
        self.stack = []

    def push(self, book):
        self.stack.append(book)
        print(f"Book returned: {book}")

    def pop(self):
        if not self.stack:
            print("No returned books.")
            return None

        book = self.stack.pop()
        print(f"Processing returned book: {book}")
        return book

    def peek(self):
        if not self.stack:
            print("No returned books.")
            return None

        return self.stack[-1]

    def display(self):
        if not self.stack:
            print("No returned books.")
        else:
            print("Returned books (top to bottom):")
            for book in reversed(self.stack):
                print(book)


books = BookStack()

books.push("Python Programming")
books.push("Data Structures")
books.push("Computer Networks")

books.display()

print("\nMost recently returned book:", books.peek())

books.pop()
books.pop()

print("\nAfter processing:")
books.display()
