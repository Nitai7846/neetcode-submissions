class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:

        m = len(grid)
        n = len(grid[0])
        vis = set()
        minHeap = [(grid[0][0],0,0)]
        directions = [[0,1],[0,-1],[1,0],[-1,0]]

        while minHeap:

            time,r,c = heapq.heappop(minHeap)
            if (r,c) in vis:
                continue 
            vis.add((r,c))

            if (r,c) == (m-1, n-1):
                return time

            for dr,dc in directions:
                newR,newC = r+dr, c+dc 
                if (newR<0 or newC<0 or newR == m or newC == n or (newR,newC) in vis):
                    continue

                newTime = max(time, grid[newR][newC])
                heapq.heappush(minHeap, (newTime, newR, newC))







                






        