class Solution:
    def decodeString(self, s: str) -> str:
      stack = []
      result = ""

      for char in s:
        if char == "[":
          if result[-3:].isdigit():
            stack.append(result[:-3])
            stack.append(result[-3:])
          elif result[-2:].isdigit():
            stack.append(result[:-2])
            stack.append(result[-2:])
          else:
            stack.append(result[:-1])
            stack.append(result[-1:])
          result = ""
        elif char == "]":
          result = result * int(stack.pop())
          result = stack.pop() + result
        else:
          result += char

      return result
