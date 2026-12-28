class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
      L = 0
      length = len(nums) + 1
      curr_sum = 0

      for R in range(len(nums)):
        curr_sum += nums[R]
        while curr_sum >= target:
          length = min(length, R - L + 1)
          curr_sum = curr_sum - nums[L]
          L += 1

      return 0 if length > len(nums) else length
