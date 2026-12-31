from collections import deque

class Queue:

    def __init__(self):
        self.buffer = deque()

    def enqueue(self, val):
        self.buffer.appendleft(val)

    def dequeue(self):
        return self.buffer.pop()

    def is_empty(self):
        return len(self.buffer) == 0

    def size(self):
        return len(self.buffer)


arr = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

arr.insert(0, '10')
arr.pop
print(arr)