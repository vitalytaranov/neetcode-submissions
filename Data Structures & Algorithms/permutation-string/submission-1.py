class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
      k = len(s1)
      window = Counter(s2[:k])
      target = Counter(s1)
      if window == target:
          return True

      for i in range(k, len(s2)):
          window[s2[i]] += 1
          outgoing = s2[i - k]
          window[outgoing] -= 1
          if window[outgoing] == 0:
              del window[outgoing]
          if window == target:
              return True

      return False
