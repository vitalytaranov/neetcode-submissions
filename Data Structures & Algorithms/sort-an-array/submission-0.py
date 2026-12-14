class Solution:
    def merge(self, nums: List[int], s: int, m: int, e: int):
        left = nums[s : m + 1]
        right = nums[m + 1 : e + 1]
        w = s
        p1 = p2 = 0

        while p1 < len(left) and p2 < len(right):
            if left[p1] <= right[p2]:
                nums[w] = left[p1]
                p1 += 1
            else:
                nums[w] = right[p2]
                p2 += 1
            w += 1
        
        while p1 < len(left):
            nums[w] = left[p1]
            p1 += 1
            w += 1
        while p2 < len(right):
            nums[w] = right[p2]
            p2 += 1
            w += 1

    def mergeSort(self, nums: List[int], s: int, e: int):
        if e - s + 1 <= 1:
            return nums

        m = (s + e) // 2
        self.mergeSort(nums, s, m)
        self.mergeSort(nums, m + 1, e)

        self.merge(nums, s, m, e)

        return nums

    def sortArray(self, nums: List[int]) -> List[int]:
        return self.mergeSort(nums, 0, len(nums) - 1)