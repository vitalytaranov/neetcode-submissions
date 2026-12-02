class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      if len(s) != len(t):
        return False

      hashmap_s = {}
      hashmap_t = {}
      n = len(s)

      for i in range(n):
        hashmap_s[s[i]] = hashmap_s.get(s[i], 0) + 1
        hashmap_t[t[i]] = hashmap_t.get(t[i], 0) + 1
      
      s_len = len(hashmap_s)
      t_len = len(hashmap_t)

      if s_len != t_len:
        return False

      for key, val in hashmap_s.items():
        if hashmap_s.get(key) != hashmap_t.get(key):
          return False
      return True