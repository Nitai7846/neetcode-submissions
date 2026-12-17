class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        n = len(nums)
        ans = []
        subset = []

        vis = [False]*n

        def dfs():

            if len(subset) == n:
                ans.append(subset.copy())
                return

            if len(subset) > n:
                return  
            
            for j in range(n):
                if not vis[j]:
                    subset.append(nums[j])
                    vis[j] = True 
                    dfs()
                    subset.pop()
                    vis[j] = False


                
        
        dfs()
        return ans 

        