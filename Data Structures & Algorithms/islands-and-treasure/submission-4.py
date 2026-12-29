class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        m = len(grid)
        n = len(grid[0])

        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        q = deque()


        def isValid(i,j,m,n):
            if i<0 or i>=m:
                return False 
            if j<0 or j>=n:
                return False
            return True 

        for i in range(0,m):
            for j in range(0,n):
                if grid[i][j] == 0:
                    q.append([i,j,0])
                    
        
    
        while q:
            for _ in range(len(q)):
                i,j,curr = q.popleft()
                curr+=1
                for di,dj in directions:
                    ni,nj = i+di, j+dj
                    if isValid(ni,nj,m,n):
                        if grid[ni][nj] == 2147483647:
                            grid[ni][nj] = curr 
                            q.append([ni,nj,curr])
                        
                        
        

            

                        










        