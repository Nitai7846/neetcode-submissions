class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adj = [[]for  _ in range(n)]

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        vis = set()
        count = 0 

        def dfs(node):

            if node in vis:
                return 
            
            vis.add(node)
            for nei in adj[node]:
                dfs(nei)
        
        for i in range(0,n):
            if i not in vis:
                count+=1
                dfs(i)
        
        return count


        