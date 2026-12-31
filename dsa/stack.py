from collections import deque


# deque is used for both queues and stacks. it is a double ended linkedlist





class Stack:
    def __index__(self):
        self.container = deque()
    def push(self, data):
        self.container.append(data)
    def pop(self):
        if(self.isEmpty()):
            raise IndexError('Stack is empty')
        self.container.pop()
    def peek(self):
        return self.container[-1]
    def isEmpty(self):
        return len(self.container) == 0
    def size(self):
        return len(self.container)

