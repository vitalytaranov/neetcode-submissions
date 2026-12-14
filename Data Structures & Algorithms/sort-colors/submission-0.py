class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counts = [0] * 3

        for i in range(len(nums)):
          if nums[i] == 0:
            counts[0] += 1
          elif nums[i] == 1:
            counts[1] += 1
          else:
            counts[2] += 1
        
        c = i = 0
        while c < 3:
          j = 0
          while j < counts[c]:
            nums[i] = c
            j += 1
            i += 1
          c += 1
