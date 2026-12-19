class Solution:
    def mySqrt(self, x: int) -> int:
      p1 = 0
      p2 = x
      mid = 0
      while p1 <= p2:
        mid = (p1 + p2) // 2
        sqr = mid * mid

        if sqr < x:
          p1 = mid + 1
        elif sqr > x:
          p2 = mid - 1
        else:
          return mid

      return p2
