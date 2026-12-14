class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)
        max_amount = 0 
        cache = {}
        def dfs(i):

            if i>=n:
                return 0
            
            if i in cache:
                return cache[i]
            
            curr_amount = nums[i]
            max_amount = max(curr_amount + dfs(i+2), dfs(i+1))
            cache[i] = max_amount
            return cache[i]

        return dfs(0)
        



        