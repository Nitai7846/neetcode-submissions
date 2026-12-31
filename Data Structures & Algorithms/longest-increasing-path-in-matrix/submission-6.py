class Solution:
      
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        m = len(matrix)
        n = len(matrix[0])
        cache = {}

        def isValid(i,j,m,n):

            if i<0 or i>=m:
                return False 
            if j<0 or j>=n:
                return False 
            return True 
        
        def dfs(i,j,m,n,matrix,last_ele):

            if not isValid(i,j,m,n):
                return 0
            
            if matrix[i][j] <= last_ele:
                return 0
            
            if (i,j) in cache:
                return cache[i,j]
            


            cache[i,j] =  1 + max(dfs(i-1,j,m,n,matrix,matrix[i][j]),
            dfs(i+1,j,m,n,matrix,matrix[i][j]),
            dfs(i,j-1,m,n,matrix,matrix[i][j]),
            dfs(i,j+1,m,n,matrix,matrix[i][j]))

            return cache[i,j]

            

        max_length = 0 
        last_ele = float('-inf')
        for i in range(0,m):
            for j in range(0,n):
                max_length = max(max_length, dfs(i,j,m,n,matrix,last_ele))
                print(max_length)
        
        return max_length


                


    
    


        