class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
      if len(s) == 0:
        return 0
      elif len(s) == 1:
        return 1

      hash_set = set(s[0])
      result = 0
      p1 = 0
      p2 = 1

      while p2 < len(s):
        while s[p2] in hash_set:
          hash_set.remove(s[p1])
          p1 += 1
        hash_set.add(s[p2])
        result = max(result, p2 - p1 + 1)
        p2 += 1

      return result
