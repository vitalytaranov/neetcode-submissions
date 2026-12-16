class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
      pre_total = 0
      post_total = 0
      pre_sum = []
      post_sum = []
      i = 0
      j = len(nums) - 1
      while i < len(nums):
        pre_total += nums[i]
        post_total += nums[j]
        pre_sum.append(pre_total)
        post_sum.append(post_total)
        i += 1
        j -= 1

      j = len(post_sum) - 1
      for i in range(len(pre_sum)):
        if pre_sum[i] == post_sum[j]:
          return i
        j -= 1

      return 0 if pre_sum[len(nums) - 2] == 0 or post_sum[len(nums) - 2] == 0 else -1