class Solution:

    def isValid(self,i,j,m,n):
        if i<0 or i>=m:
            return False
        if j<0 or j>=n:
            return False
        return True 
    
    def dfs(self,i,j,m,n,cache,obstacleGrid):

        if not self.isValid(i,j,m,n):
            return 0
        
        if obstacleGrid[i][j] == 1:
            return 0
        
        if i == m-1 and j == n-1:
            return 1
        
        if (i,j) in cache:
            return cache[i,j]
        
        cache[i,j] = self.dfs(i+1,j,m,n,cache,obstacleGrid) + self.dfs(i,j+1,m,n,cache,obstacleGrid)
        return cache[i,j]
        

    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:

        cache = {}
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        return self.dfs(0,0,m,n,cache,obstacleGrid)
        