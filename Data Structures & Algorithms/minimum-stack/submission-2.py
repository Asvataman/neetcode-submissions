class MinStack:

    def __init__(self):
        self.min_stack = []
        self.stack = []
        

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            self.min_stack.append(val)
            self.stack.append(val)
        else:
            self.min_stack.append(min(self.min_stack[-1], val))
            self.stack.append(val)
        return
        

    def pop(self) -> None:
        val = self.stack.pop()
        self.min_stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
        
