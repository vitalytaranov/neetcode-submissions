class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
      hash_map = {}

      for i in range(len(nums)):
        if nums[i] in hash_map:
          hash_map[nums[i]] += 1
        else:
          hash_map[nums[i]] = 1
      
      result = []
      for key in hash_map:
        if hash_map[key] > len(nums) // 3:
          result.append(key)
      
      return result
