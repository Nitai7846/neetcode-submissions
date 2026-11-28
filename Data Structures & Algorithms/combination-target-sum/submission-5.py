class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        n = len(nums)
        ans = []
        subset = []

        def dfs(i, val):

            if val == target:
                ans.append(subset[:])
                return 
            
            if i>=n:
                return

            if val > target:
                return 
            
            for j in range(i, n):
                val += nums[j]
                subset.append(nums[j])
                dfs(j,val)
                val -= nums[j]
                subset.pop()
                
        
        dfs(0, 0)
        return ans 




        