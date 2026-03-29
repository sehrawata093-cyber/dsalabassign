
class DynamicArray:
    def __init__(self, capacity=2):
        self.capacity = capacity
        self.size = 0
        self.arr = [None] * self.capacity

    def append(self, x):
        if self.size == self.capacity:
            self._resize()
        self.arr[self.size] = x
        self.size += 1
        print(f"Appended {x} | Size: {self.size}, Capacity: {self.capacity}")

    def _resize(self):
        print("Resizing...")
        self.capacity *= 2
        new_arr = [None] * self.capacity
        for i in range(self.size):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def pop(self):
        if self.size == 0:
            return "Array is empty"
        val = self.arr[self.size - 1]
        self.size -= 1
        return val

    def __str__(self):
        return str(self.arr[:self.size])



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, x):
        new_node = Node(x)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, x):
        new_node = Node(x)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete(self, x):
        temp = self.head
        prev = None

        while temp:
            if temp.data == x:
                if prev:
                    prev.next = temp.next
                else:
                    self.head = temp.next
                return
            prev = temp
            temp = temp.next

    def traverse(self):
        temp = self.head
        res = []
        while temp:
            res.append(temp.data)
            temp = temp.next
        print(res)



class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, x):
        new_node = DNode(x)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        new_node.prev = temp

    def insert_after(self, target, x):
        temp = self.head
        while temp:
            if temp.data == target:
                new_node = DNode(x)
                new_node.next = temp.next
                new_node.prev = temp
                if temp.next:
                    temp.next.prev = new_node
                temp.next = new_node
                return
            temp = temp.next

    def delete_position(self, pos):
        if not self.head:
            return

        temp = self.head
        if pos == 0:
            self.head = temp.next
            if self.head:
                self.head.prev = None
            return

        for _ in range(pos):
            temp = temp.next
            if not temp:
                return

        if temp.prev:
            temp.prev.next = temp.next
        if temp.next:
            temp.next.prev = temp.prev

    def traverse(self):
        temp = self.head
        res = []
        while temp:
            res.append(temp.data)
            temp = temp.next
        print(res)



class Stack:
    def __init__(self):
        self.top = None

    def push(self, x):
        node = Node(x)
        node.next = self.top
        self.top = node

    def pop(self):
        if not self.top:
            return "Stack Underflow"
        val = self.top.data
        self.top = self.top.next
        return val

    def peek(self):
        return self.top.data if self.top else None



class Queue:
    def __init__(self):
        self.front_node = None
        self.rear = None

    def enqueue(self, x):
        node = Node(x)
        if not self.rear:
            self.front_node = self.rear = node
            return
        self.rear.next = node
        self.rear = node

    def dequeue(self):
        if not self.front_node:
            return "Queue Underflow"
        val = self.front_node.data
        self.front_node = self.front_node.next
        if not self.front_node:
            self.rear = None
        return val

    def front(self):
        return self.front_node.data if self.front_node else None



def is_balanced(expr):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}

    for char in expr:
        if char in "({[":
            stack.push(char)
        elif char in ")}]":
            if not stack.top or stack.pop() != pairs[char]:
                return False

    return stack.top is None


# ===============================
# MAIN TEST RUNNER
# ===============================
if __name__ == "__main__":

    print("\n--- Dynamic Array ---")
    arr = DynamicArray(2)
    for i in range(10):
        arr.append(i)
    print("Array:", arr)

    for _ in range(3):
        print("Popped:", arr.pop())
    print("After Pops:", arr)

    print("\n--- Singly Linked List ---")
    sll = SinglyLinkedList()
    sll.insert_beginning(3)
    sll.insert_beginning(2)
    sll.insert_beginning(1)
    sll.insert_end(4)
    sll.insert_end(5)
    sll.traverse()
    sll.delete(3)
    sll.traverse()

    print("\n--- Doubly Linked List ---")
    dll = DoublyLinkedList()
    dll.insert_end(1)
    dll.insert_end(2)
    dll.insert_end(3)
    dll.insert_after(2, 99)
    dll.traverse()
    dll.delete_position(1)
    dll.traverse()

    print("\n--- Stack ---")
    stack = Stack()
    stack.push(10)
    stack.push(20)
    print("Pop:", stack.pop())
    print("Peek:", stack.peek())

    print("\n--- Queue ---")
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    print("Dequeue:", queue.dequeue())
    print("Front:", queue.front())

    print("\n--- Parentheses Checker ---")
    tests = ["([])", "([)]", "(((", ""]
    for t in tests:
        print(t, "->", is_balanced(t))