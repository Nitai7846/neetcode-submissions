class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        m = len(board)
        n = len(board[0])
        directions = [(0,1),(0,-1),(-1,0),(1,0)]
        vis = set()

        def isValid(i,j,m,n):
            if i<0 or i>=m:
                return False 
            if j<0 or j>=n:
                return False 
            return True 
        
        def dfs(i,j,curr,m,n,vis,board):
            
            if curr == len(word):
                return True

            if not isValid(i, j, m, n):
                return False

            if (i,j) in vis:
                return False

            if board[i][j] != word[curr]:
                return False

            vis.add((i,j))
            
            for di,dj in directions:
                ni,nj = i+di,j+dj
                if dfs(ni, nj, curr + 1, m, n, vis, board):
                    return True

            vis.remove((i,j))
            return False

        
        curr = 0 
        for i in range(0,m):
            for j in range(0,n):
                if board[i][j] == word[curr]:
                    if dfs(i,j,curr,m,n,vis,board):
                        return True 
        
        return False
                    
        








        