class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adj = [[] for _ in range(n)]
        vis = set()
        count = 0 

        for u,v in edges:
            adj[v].append(u)
            adj[u].append(v)

        def dfs(node):
            if node in vis:
                return 
            
            vis.add(node)
            for nei in adj[node]:
                dfs(nei)
        
        for i in range(n):
            if i not in vis:
                count+=1
                dfs(i)
        
        return count
        