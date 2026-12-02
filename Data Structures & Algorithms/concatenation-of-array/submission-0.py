class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (len(nums) * 2)
        for i in range(n):
          ans[i] = nums[i]
          ans[len(nums) + i] = nums[i]
        return ans
