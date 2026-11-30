class Solution:

    def isValid(self, i, j, m, n):
        if i<0 or i>=m:
            return False 
        if j<0 or j>=n:
            return False
        return True
    
    def dfs(self, i, j, m, n, board, vis, word, curr_index):

        if curr_index == len(word):
            return True

        if not self.isValid(i,j,m,n):
            return False

        if vis[i][j]:
            return False
        
        if board[i][j] != word[curr_index]:
            return False 
        
        vis[i][j] = True 

        down = self.dfs(i+1, j, m, n, board, vis, word, curr_index+1)
        up = self.dfs(i-1, j, m, n, board, vis, word, curr_index+1)
        right = self.dfs(i, j+1, m, n, board, vis, word, curr_index+1)
        left = self.dfs(i, j-1, m, n, board, vis, word, curr_index+1)

        vis[i][j] = False

        return down or up or right or left


    def exist(self, board: List[List[str]], word: str) -> bool:

        m = len(board)
        n = len(board[0])

        vis = [[False] * n for _ in range(m)]

        for i in range(0, m):
            for j in range(0, n):
                if self.dfs(i,j,m,n,board,vis,word,0):
                    return True 
        
        return False


        