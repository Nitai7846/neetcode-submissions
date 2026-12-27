class Solution:

    def isValid(self,i,j,m,n):
        if i<0 or i>=m:
            return False 
        if j<0 or j>=n:
            return False
        return True 
    
    def dfs(self,i,j,m,n,board):
        
        if not self.isValid(i,j,m,n):
            return 
        
        if board[i][j] == 'X':
            return 
        
        if board[i][j] == '#':
            return 
        
        if board[i][j] == 'O':
            board[i][j] = '#'
            self.dfs(i+1,j,m,n,board)
            self.dfs(i-1,j,m,n,board)
            self.dfs(i,j+1,m,n,board)
            self.dfs(i,j-1,m,n,board)

    def solve(self, board: List[List[str]]) -> None:

        m = len(board)
        n = len(board[0])

        for i in range(0,m):
            self.dfs(i,0,m,n,board)
        
        for j in range(0,n):
            self.dfs(0,j,m,n,board)

        for i in range(0,m):
            self.dfs(i,n-1,m,n,board)
        
        for j in range(0,n):
            self.dfs(m-1,j,m,n,board)
        

        for i in range(0,m):
            for j in range(0,n):
                if board[i][j] == "#":
                    board[i][j] = "O"
                else:
                    board[i][j] = 'X'
        



        