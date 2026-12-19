class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = [i for i in range(n+1)]
        rank = [1] * (n+1)

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]] #path halving
                x = parent[x]

            return x
        
        def union(a, b):
            p1, p2 = find(a), find(b)
            if p1 == p2:
                return False # already connected - > cycle found!
            
            if rank[p2] > rank[p1]:
                parent[p1] = p2
                rank[p2] += rank[p1]
            else:
                parent[p2] = p1
                rank[p1] += rank[p2]
            return True

        for a, b in edges:
            if not union(a, b):
                return [a, b]