class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = {}
        result = 0

        for i in range(len(nums)):
          if nums[i] in hashmap:
            hashmap[nums[i]] += 1
          else:
            hashmap[nums[i]] = 1

        tmp = 0
        for key in hashmap:
          if hashmap[key] > tmp:
            tmp = hashmap[key]
            result = key
        
        return result
        