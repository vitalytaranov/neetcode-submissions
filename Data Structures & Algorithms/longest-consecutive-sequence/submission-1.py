class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
      if len(nums) < 1:
        return 0

      seq_set = set(nums)
      result = 1
      local_result = 1
      for i in range(len(nums)):
        if nums[i] - 1 in seq_set:
          continue
        if nums[i] + 1 in seq_set:
          curr = nums[i] + 1
          while curr in seq_set:
            curr += 1
            local_result += 1
          if result < local_result:
            result = local_result
          local_result = 1

      return result
