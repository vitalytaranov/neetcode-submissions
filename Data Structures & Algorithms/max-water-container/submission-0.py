class Solution:
    def maxArea(self, heights: List[int]) -> int:
      result = min(heights[0], heights[1])
      p1 = 0
      p2 = len(heights) - 1

      while p1 < p2:
        res = min(heights[p1], heights[p2]) * (p2 - p1)
        if heights[p1] < heights[p2]:
          p1 += 1
        elif heights[p1] > heights[p2]:
          p2 -= 1
        else:
          p1 += 1
          p2 -= 1

        if res > result:
          result = res
        
      return result