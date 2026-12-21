class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        adj = [[] for _ in range(numCourses)]
        inDegree = [0]*numCourses
        ans = []
        canFinish = 0 

        for it in prerequisites:
            u = it[0]
            v = it[1]

            adj[v].append(u)
        
        for i in range(len(adj)):
            for node in adj[i]:
                inDegree[node] += 1 
                
        q = deque()

        for node in range(numCourses):
            if inDegree[node] == 0:
                q.append(node)
        
        while q:
            node = q.popleft()
            canFinish += 1
            ans.append(node)
            for nei in adj[node]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)

        if canFinish == numCourses:
            return ans 
        else:
            return []   

            