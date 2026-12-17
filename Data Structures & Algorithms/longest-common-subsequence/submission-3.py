class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        n1 = len(text1)
        n2 = len(text2)
        i, j = 0, 0 
        cache = {}


        def dfs(i,j):

            if i == n1 or j == n2:
                return 0 
            
            if (i,j) in cache:
                return cache[i,j]
            
            if text1[i] == text2[j]:
                cache[i,j] = 1 + dfs(i+1, j+1)
                return cache[i,j]

            elif text1[i] != text2[j]:
                cache[i,j] =  max(dfs(i+1, j), dfs(i,j+1))
                return cache[i,j]

        return dfs(i,j)


        