class Solution:
    def isPalindrome(self, s: str) -> bool:
      p1 = 0
      p2 = len(s) - 1
      while p1 <= p2:
        if s[p1] != s[p2]:
          return False
        p1 += 1
        p2 -= 1

      return True


    def validPalindrome(self, s: str) -> bool:
      p1 = 0
      p2 = len(s) - 1
      deleted = False

      while p1 <= p2:
        if s[p1] != s[p2]:
          return self.isPalindrome(s[p1:p2]) or self.isPalindrome(s[p1 + 1:p2 + 1])
        p1 += 1
        p2 -= 1
      
      return True
