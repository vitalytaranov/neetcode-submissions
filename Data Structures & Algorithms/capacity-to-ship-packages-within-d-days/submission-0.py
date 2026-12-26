class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
      left = max(weights)
      right = sum(weights)
      result = right

      def canShip(cap: int) -> bool:
        ships = 1
        curr_cap = cap
        for w in weights:
          if curr_cap - w < 0:
            ships += 1
            curr_cap = cap
          curr_cap -= w
        return ships <= days

      while left <= right:
        cap = (left + right) // 2
        if canShip(cap):
          result = min(result, cap)
          right = cap - 1
        else:
          left = cap + 1
      
      return result
