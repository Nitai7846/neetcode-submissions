class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:

        n = len(tasks)
        tasks = [[start, duration, i] 
        for i, (start, duration) in enumerate(tasks)]
        tasks.sort(key=lambda x: x[0])

        ans = []
        minHeap  = []

        time = tasks[0][0] 
        i = 0 
        while minHeap or i<n:
            while i<n and time >= tasks[i][0]:
                heapq.heappush(minHeap, [tasks[i][1], tasks[i][2]])
                i+=1
            
            if not minHeap:
                time = tasks[i][0]
            else:
                procTime, index = heapq.heappop(minHeap)
                time += procTime 
                ans.append(index)
        return ans

            

            






        

            













        