class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        res = []
        for i, num in enumerate(nums):
            if num not in hashmap: 
                hashmap[num] = i
            other = target - num
            if other in hashmap and hashmap[other] != i:
                res = [hashmap[other], i]
                break
      
        return res