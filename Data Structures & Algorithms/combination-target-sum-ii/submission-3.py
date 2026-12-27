class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        n = len(candidates)
        candidates.sort()
        ans = []
        subset = []

        def dfs(i,val):

            if val == target:
                ans.append(subset[:])
                return 
            
            if i>=n or val>target:
                return 
            
            val += candidates[i]
            subset.append(candidates[i])
            dfs(i+1, val)

            subset.pop()
            val -= candidates[i]

            while i+1 < n and candidates[i] == candidates[i+1]:
                i+=1
            dfs(i+1,val)
        
        dfs(0,0)
        return ans 




        