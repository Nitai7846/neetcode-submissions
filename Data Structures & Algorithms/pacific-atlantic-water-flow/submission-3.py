class Solution:

    def isValid(self,i,j,m,n):

        if i<0 or i>=m:
            return False
        if j<0 or j>=n:
            return False
        return True 
    
    def dfs(self,i,j,m,n,prev_height,vis,grid):

        if not self.isValid(i,j,m,n):
            return 
        
        if grid[i][j] < prev_height:
            return False
        
        if vis[i][j]:
            return False 
        
        vis[i][j] = True

        self.dfs(i+1,j,m,n,grid[i][j],vis,grid)
        self.dfs(i-1,j,m,n,grid[i][j],vis,grid)
        self.dfs(i,j+1,m,n,grid[i][j],vis,grid)
        self.dfs(i,j-1,m,n,grid[i][j],vis,grid)

        
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        m = len(heights)
        n = len(heights[0])

        vis_atlantic = [[False]*n for _ in range(m)]
        vis_pacific = [[False]*n for _ in range(m)]

        for i in range(0,n):
            self.dfs(0,i,m,n,heights[0][i],vis_pacific, heights)
        
        for i in range(m):
            self.dfs(i, 0, m, n, heights[i][0], vis_pacific, heights)

        for i in range(n):
            self.dfs(m-1, i, m, n, heights[m-1][i], vis_atlantic, heights)

        for i in range(m):
            self.dfs(i, n-1, m, n, heights[i][n-1], vis_atlantic, heights)

        ans = []

        for i in range(0, m):
            for j in range(0, n):
                if vis_pacific[i][j] and vis_atlantic[i][j]:
                    ans.append([i,j])

        return ans




        