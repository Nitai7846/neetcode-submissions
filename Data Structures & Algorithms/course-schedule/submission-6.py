class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        inDegree = [0]*numCourses
        finish = 0 

        for it in prerequisites:
            u = it[0]
            v = it[1]
            
            adj[v].append(u)
        
        for i in range(0, len(adj)):
            for j in (adj[i]):
                inDegree[j] += 1
        
        q = deque()

        for i in range(numCourses):
            if inDegree[i] == 0:
                q.append(i)
        
        while q:

            node = q.popleft()
            finish+=1 

            for neigbhor in adj[node]:
                inDegree[neigbhor] -= 1
                if inDegree[neigbhor] == 0:
                    q.append(neigbhor)
        
        if numCourses == finish:
            return True 
        else:
            return False
