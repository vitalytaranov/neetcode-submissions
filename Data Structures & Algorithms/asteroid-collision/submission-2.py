class Solution:
    def is_opposite_dir(self, stack: List[int], ast: int) -> bool:
      return stack and (stack[-1] > 0 and ast < 0 or stack[-1] < 0 and ast > 0)

    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
      stack = []

      for ast in asteroids:
        destroyed = False
        while stack and stack[-1] > 0 and ast < 0:
          if stack[-1] < -ast:
            stack.pop()
            continue
          if stack[-1] == -ast:
            stack.pop()
            destroyed = True
            break
          elif stack[-1] > -ast:
            destroyed = True
            break
        if not destroyed:
          stack.append(ast)

      return stack
