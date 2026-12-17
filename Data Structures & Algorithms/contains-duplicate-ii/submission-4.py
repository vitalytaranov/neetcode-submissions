class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k == 0:
            return False

        hash_table = {}
        for i in range(len(nums)):
            if nums[i] in hash_table:
                if abs(hash_table[nums[i]] - i) <= k:
                    return True
                hash_table[nums[i]] = i
            else:
                hash_table[nums[i]] = i

        return False
    