class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        n = len(nums)
        nums.sort()

        ans = []
        subset = []

        def dfs(i):

            if i==n:
                ans.append(subset[:])
                return 
            
            if i>=n:
                return 
            
            
            subset.append(nums[i])
            dfs(i+1)
            while i+1<n and nums[i+1] == nums[i]:
                i+=1
            subset.pop()
            dfs(i+1)

        dfs(0)
        return ans


        