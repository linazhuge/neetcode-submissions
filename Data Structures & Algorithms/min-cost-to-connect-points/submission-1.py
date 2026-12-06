class UF:
    def __init__(self, n):
        self.num_components = n
        self.parent = [0] * n
        for i in range(n):
            self.parent[i] = i

    def union(self, i, j):
        par_i = self.find(i)
        par_j = self.find(j)
        if par_i == par_j:
            return False
        else:
            self.parent[par_i] = par_j
            self.num_components -= 1

        return True

    def find(self, x):
        if self.parent[x] == x:
            return x
        else:
            return self.find(self.parent[x])

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        edges = []
        for i in range(len(points)):
            for j in range(i):
                xi, yi = points[i]
                xj, yj = points[j]
                heapq.heappush(edges, (abs(xi-xj) + abs(yi-yj), i, j))

        uf = UF(len(points))
        total = 0
        while edges and uf.num_components > 1:
            dist, i, j = heapq.heappop(edges)
            if uf.union(i, j):
                total += dist
            
        return total

        
    
