class MyStack:

    def __init__(self):
      self.queue = deque()
      self.rev_queue = deque()

    def push(self, x: int) -> None:
      if self.empty():
        self.queue.append(x)
      else:
        new_queue = deque([x])
        while True:
          if not self.empty():
            new_queue.append(self.queue.popleft())
          else:
            break
        self.queue = new_queue


    def pop(self) -> int:
      if self.empty():
        return 0
      return self.queue.popleft()

    def top(self) -> int:
      return self.queue[0]

    def empty(self) -> bool:
      return len(self.queue) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()