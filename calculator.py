from stack import Stack

class RPNCalculator():
    def __init__(self, stack : Stack):
        self.stack = stack

    def add(self):
        if self.stack.length() < 2:
            print("Error: Not enough elements in the stack")
            return
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(a + b)

    def subtract(self):
        if self.stack.length() < 2:
            print("Error: Not enough elements in the stack")
            return
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(a - b)

    def multiply(self):
        if self.stack.length() < 2:
            print("Error: Not enough elements in the stack")
            return
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(a * b)

    def divide(self):
        if self.stack.length() < 2:
            print("Error: Not enough elements in the stack")
            return
        b = self.stack.pop()
        a = self.stack.pop()
        if b == 0:
            print("Error: Division by zero")
            self.stack.push(a)
            self.stack.push(b)
            return
        self.stack.push(a / b)

    def show_stack_debug(self):
        print("-- Current Stack --")
        print(self.stack.dump())

    def dump_stack(self):
        return self.stack.dump_list()