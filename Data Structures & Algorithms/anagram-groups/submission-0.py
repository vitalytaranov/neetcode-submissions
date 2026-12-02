class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
      anagrams = {}
      result = []
      
      for i in range(len(strs)):
        key = "".join(sorted(strs[i]))
        if key in anagrams:
          anagrams[key].append(strs[i])
        else:
          anagrams[key] = [strs[i]]

      for key in anagrams:
        result.append(anagrams[key])
        
      return result