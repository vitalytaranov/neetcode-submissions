class Solution:
    def reverseString(self, s: List[str]) -> None:
      if len(s) < 2:
        return

      p1 = 0
      p2 = len(s) - 1
      while p1 < p2:
        p2_val = s[p1]
        s[p1] = s[p2]
        s[p2] = p2_val
        p1 += 1
        p2 -= 1
        print(s)

        