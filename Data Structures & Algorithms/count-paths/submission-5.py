class Solution:

    def isValid(self,i,j,m,n):
        if i<0 or i>=m:
            return False
        if j<0 or j>=n:
            return False
        return True
    
    def dfs(self,i,j,m,n,cache):

        if not self.isValid(i,j,m,n):
            return 0
        
        if i == m-1 and j == n-1:
            return 1 
        
        if (i,j) in cache:
            return cache[i,j]

        cache[i,j] = self.dfs(i+1,j,m,n,cache) + self.dfs(i,j+1,m,n,cache)
        return cache[i, j]


    def uniquePaths(self, m: int, n: int) -> int:

        cache = {}
        return self.dfs(0, 0, m, n, cache)

        