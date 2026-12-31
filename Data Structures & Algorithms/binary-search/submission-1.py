class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        #pick the middle element, and then decide which half of the array to keep
        l, r = 0, len(nums) - 1
        #0+6/2 = 3, l = 4, r = 6 -> 11/2 = 5

        #4 + 5 = 9 // 2 = 4


        while l <= r:
            m = (l + r + 1) // 2 # 5
            print(m)
            if nums[m] == target: 
                return m 
            elif nums[m] < target: # 5<9 
                l = m + 1 

            elif nums[m] > target: 
                r = m - 1
        
        return - 1



        
        # while n != target and n > 0:
        #     n = n//2
        #     print('n ' + str(n), 'val ' + str(nums[n]))
        #     if nums[n] == target:
        #         return n
        #     elif nums[n] > target:
        #         nums = nums[0: n-1]
        #     elif nums[n] < target:
        #         nums = nums[n+1:]
        # return -1
                          