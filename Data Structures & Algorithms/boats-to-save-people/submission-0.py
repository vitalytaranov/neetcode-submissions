class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
      result = 0
      people.sort()
      p1 = 0
      p2 = len(people) - 1

      while p1 <= p2:
        if people[p1] + people[p2] <= limit:
          p1 += 1
          p2 -= 1
        else:
          p2 -= 1
        result += 1

      return result
