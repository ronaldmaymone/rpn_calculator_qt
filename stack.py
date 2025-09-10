import numpy as np

class Stack():
    def __init__(self):
        self.data = []

    def push(self, _n):
        self.data.append(_n)

    def pop(self):
        if not self.data:
            return None
        return self.data.pop()

    def isEmpty(self):
        return len(self.data) == 0

    def dump(self):
        text = ""
        for val in self.data:
            text += f"{val}\n"
        return text

    def dump_list(self) -> list:
        return self.data.copy()
    
    def length(self):
        return len(self.data)