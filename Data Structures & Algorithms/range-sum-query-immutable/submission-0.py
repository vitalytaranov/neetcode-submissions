class NumArray:

    def __init__(self, nums: List[int]):
      self.prefix_sum = []
      s = 0
      for i in range(len(nums)):
        s += nums[i]
        self.prefix_sum.append(s)

    def sumRange(self, left: int, right: int) -> int:
      pre_right = self.prefix_sum[right]
      pre_left = self.prefix_sum[left - 1] if left > 0 else 0
      return pre_right - pre_left


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)