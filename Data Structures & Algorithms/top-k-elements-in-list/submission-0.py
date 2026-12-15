class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
      bucket = [0] * 2001
      result = []
      
      for i in range(len(nums)):
        if nums[i] <= 0:
          bucket[abs(nums[i])] += 1
        else:
          bucket[nums[i] + 1000] += 1
      
      top_val = 0
      top_idx = -1
      for i in range(k):
        for j in range(len(bucket)):
          if top_val < bucket[j]:
            top_val = bucket[j]
            top_idx = j
        if top_idx <= 1000:
          result.append(-top_idx)
        else:
          result.append(top_idx - 1000)
        bucket[top_idx] = -1
        top_val = 0
        top_idx = -1

      return result