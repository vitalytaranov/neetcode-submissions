class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
      result = -1
      L = 0
      R = len(nums) - 1
      nums.sort()
      print(nums)

      while L < R:
        twoSum = nums[L] + nums[R]
        if twoSum < k:
          result = max(twoSum, result)
          L += 1
        elif nums[L] > nums[R]:
          L += 1
        else:
          R -= 1

      return result