class Solution:

    def isValid(self, i, j, m, n):
        return 0 <= i < m and 0 <= j < n

    def dfs(self, i, j, m, n, grid, cache):

        if not self.isValid(i, j, m, n):
            return float('inf')

        if i == m-1 and j == n-1:
            return grid[i][j]

        if (i, j) in cache:
            return cache[i, j]

        cache[i, j] = grid[i][j] + min(
            self.dfs(i+1, j, m, n, grid, cache),
            self.dfs(i, j+1, m, n, grid, cache)
        )

        return cache[i, j]

    def minPathSum(self, grid: List[List[int]]) -> int:

        m = len(grid)
        n = len(grid[0])
        cache = {}

        return self.dfs(0, 0, m, n, grid, cache)
        