class Solution:
    h_delim = "|"
    s_delim = ";"

    def encode(self, strs: List[str]) -> str:
      if len(strs) == 0:
        return ""
      encoded = ""

      for i in range(len(strs)):
        encoded += str(len(strs[i]))
        if i != len(strs) - 1:
          encoded += self.s_delim

      encoded += self.h_delim
      
      for i in range(len(strs)):
        encoded += strs[i]
      
      return encoded
      

    def decode(self, s: str) -> List[str]:
      if len(s) == 0:
        return []

      head_str = s.split(self.h_delim)
      head = list(map(int, head_str[0].split(self.s_delim)))
      strs = s[s.index("|")+1:]

      result = []
      s_idx = 0
      for i in range(len(head)):
        result.append(strs[s_idx: s_idx + head[i]])
        s_idx = s_idx + head[i]

      return result