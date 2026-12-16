class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
      prefix = []
      prefix_sum = 1
      suffix = [1] * len(nums)
      suffix_sum = 1
      i = 0
      j = len(nums) - 1

      while i < len(nums):
        prefix_sum *= nums[i]
        suffix_sum *= nums[j]
        prefix.append(prefix_sum)
        suffix[j] = suffix_sum
        i += 1
        j -= 1
      
      result = []
      for i in range(len(nums)):
        left_sum = prefix[i - 1] if i > 0 else 1
        right_sum = suffix[i + 1] if i < len(nums) - 1 else 1
        result.append(left_sum * right_sum)

      return result
