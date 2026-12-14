class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
      """
      Do not return anything, modify nums1 in-place instead.
      """
      left = nums1[0:m] if m > 0 else []
      right = nums2
      p1 = p2 = 0
      w = 0

      while p1 < len(left) and p2 < len(right):
        if left[p1] <= right[p2]:
          nums1[w] = left[p1]
          p1 += 1
        else:
          nums1[w] = right[p2]
          p2 += 1
        w += 1
      
      while p1 < len(left):
        nums1[w] = left[p1]
        p1 += 1
        w += 1
      while p2 < len(right):
        nums1[w] = right[p2]
        p2 += 1
        w += 1