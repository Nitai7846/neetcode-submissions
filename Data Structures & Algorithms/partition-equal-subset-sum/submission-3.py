class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        n = len(nums)
        total_sum = sum(nums)
        target = total_sum // 2
        if total_sum % 2 != 0:
            return False 
        
        cache = {}
        
        def dfs(i, curr_sum):

            if curr_sum == target:
                return True 
            
            if curr_sum > target:
                return 
            
            if i>=n:
                return
            
            if (i,curr_sum) in cache:
                return cache[(i,curr_sum)]
            
            curr_sum+=nums[i]
            ans1 = dfs(i+1,curr_sum)
            curr_sum-=nums[i]
            ans2 = dfs(i+1,curr_sum)

            cache[(i,curr_sum)] = ans1 or ans2
            return cache[(i,curr_sum)]




        
        if dfs(0,0):
            return True
        else:
            return False




        