class Solution:

    def roblinear(self, nums):

        n  = len(nums)
        max_money = 0
        cache = {}

        def dfs(i):

            if i>=n:
                return 0
            
            if i in cache:
                return cache[i]

            cache[i] = max((nums[i] + dfs(i+2)), dfs(i+1))
            return cache[i]
        
        return dfs(0)


    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        
        case1 = self.roblinear(nums[:-1])
        case2 = self.roblinear(nums[1:])

        return max(case1, case2)
            


        
        
        