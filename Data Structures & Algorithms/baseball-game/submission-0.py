class Solution:
    def calPoints(self, operations: List[str]) -> int:
      stack = []
      for i in range(len(operations)):
        if operations[i] == "+":
          prev = stack[len(stack) - 2];
          curr = stack[len(stack) - 1]
          stack.append(prev + curr)
        elif operations[i] == "D":
          stack.append(stack[len(stack) - 1] * 2)
        elif operations[i] == "C":
          stack.pop()
        else:
          stack.append(int(operations[i]))
      result = 0
      while len(stack) > 0:
        result += stack.pop()
      return result
