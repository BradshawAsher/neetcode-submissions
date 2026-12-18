from collections import defaultdict

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #do we turn this into a dict adjacency list first?

        parent = [i for i in range(n)]
        rank = [1] * n # tracks size of each component

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]] #path compression
                x = parent[x]
            
            return x

        def union(a, b):
            p1, p2 = find(a), find(b)
            if p1 == p2:
                return 0 #already in the same component
            
            if rank[p2] > rank[p1]:
                parent[p1] = p2
                rank[p2] += rank[p1]

            else:
                parent[p2] = p1
                rank[p1] += rank[p2]
            return 1 #successfully merged 2 components

        
        res = n
        for a, b in edges:
            res -= union(a, b)
        
        return res


