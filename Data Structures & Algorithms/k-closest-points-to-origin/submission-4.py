class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        n = len(points)
        minHeap = []

        for i in range(0, n):
            dist = -((points[i][0] - 0) ** 2 + (points[i][1] - 0) ** 2)
            heapq.heappush(minHeap, [dist, points[i][0], points[i][1]])

            if len(minHeap) > k:
                heapq.heappop(minHeap)
        
        res = []
        while minHeap:
            dist, x, y = heapq.heappop(minHeap)
            res.append([x,y])
            
        return res 

            

        
        