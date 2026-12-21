class Solution:
    def reverse(self, nums: List[int], start: int, end: int) -> None:
      p1 = start
      p2 = end

      while p1 < p2:
        tmp = nums[p2]
        nums[p2] = nums[p1]
        nums[p1] = tmp
        p1 += 1
        p2 -= 1

    def rotate(self, nums: List[int], k: int) -> None:
      """
      Do not retu                                                                                               rn anything, modify nums in-place instead.
      """
      k = k % len(nums)
      self.reverse(nums, 0, len(nums) - 1)
      self.reverse(nums, 0, k - 1)
      self.reverse(nums, k, len(nums) - 1)
