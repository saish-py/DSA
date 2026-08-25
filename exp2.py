class TicketQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, person):
        self.queue.append(person)
        print(f"Ticket booked: {person}")

    def dequeue(self):
        if not self.queue:
            print("No people in queue.")
            return None

        person = self.queue.pop(0)
        print(f"Processing: {person}")
        return person

    def peek(self):
        if not self.queue:
            print("No people in queue.")
            return None

        return self.queue[0]

    def display(self):
        if not self.queue:
            print("No people in queue.")
        else:
            print("People in queue:")
            for person in self.queue:
                print(person)


tickets = TicketQueue()

tickets.enqueue("Rahul")
tickets.enqueue("Priya")
tickets.enqueue("Amit")

tickets.display()

print("\nFirst person:", tickets.peek())

tickets.dequeue()
tickets.dequeue()

print("\nAfter processing:")
tickets.display()
