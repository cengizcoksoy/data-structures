# Part 1 - Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    def delete(self, target):
        current = self.head
        previous = None

        while current:
            if current.data == target:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                return True

            previous = current
            current = current.next

        return False

    def length(self):
        count = 0
        current = self.head

        while current:
            count += 1
            current = current.next

        return count

    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result

    # Part 1 - Tests

ll = LinkedList()

for val in [10, 20, 30, 40, 50]:
    ll.insert_at_end(val)

ll.display()
print(ll.length())

ll.delete(30)

ll.display()
print(ll.to_list())

# Part 2 - Stack: Bracket Validator

def is_balanced(text):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in text:
        if char in "([{":
            stack.append(char)

        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0


# Part 2 - Tests

print(is_balanced("()"))
print(is_balanced("({[]})"))
print(is_balanced("(["))
print(is_balanced("([)]"))
print(is_balanced("hello (world)"))

# Part 3 - Queue: Task Processor

from collections import deque


class TaskProcessor:
    def __init__(self):
        self.tasks = deque()

    def add_task(self, name):
        self.tasks.append(name)

    def process_next(self):
        if self.tasks:
            return self.tasks.popleft()

        return None


# Part 3 - Tests

processor = TaskProcessor()

processor.add_task("Send email")
processor.add_task("Process payment")
processor.add_task("Generate report")

print(processor.process_next())
print(processor.process_next())
print(processor.process_next())
print(processor.process_next())

# Stretch Challenge - Doubly Linked List

class DoublyNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
     def __init__(self):
        self.head = None
        self.tail = None

     def insert_at_end(self, data):
        new_node = DoublyNode(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node
     def display_reverse(self):
        current = self.tail

        while current:
            print(current.data, end=" -> ")
            current = current.prev

        print("None")

     def delete(self, target):
        current = self.head

        while current:
            if current.data == target:

                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev

                return True

            current = current.next

        return False

     # Stretch Challenge - Tests

dll = DoublyLinkedList()

for val in [10, 20, 30, 40, 50]:
    dll.insert_at_end(val)

print("Reverse display:")
dll.display_reverse()

print("After deleting 30:")
dll.delete(30)
dll.display_reverse()