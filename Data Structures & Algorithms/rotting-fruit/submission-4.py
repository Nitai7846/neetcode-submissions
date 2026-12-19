class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        m = len(grid)
        n = len(grid[0])

        count_fresh = 0
        q = deque()
        time = 0

        for i in range(0,m):
            for j in range(0,n):
                if grid[i][j] == 2:
                    q.append([i,j])
                elif grid[i][j] == 1:
                    count_fresh += 1
        
        directions = [(-1,0),(1,0),(0,-1),(0,1)]

        def isValid(i,j,m,n):
            if i<0 or i>=m:
                return False
            if j<0 or j>=n:
                return False
            return True 
        
        while q and count_fresh>0:
            time+=1
            for _ in range(len(q)):
                r,c = q.popleft()
                for direction in directions:
                    nr,nc = r+direction[0], c+direction[1]
                    if isValid(nr,nc,m,n) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append([nr,nc])
                        count_fresh-=1
                
        print(count_fresh)
        print(time)

        if count_fresh == 0:
            return time 
        else:
            return -1 






        