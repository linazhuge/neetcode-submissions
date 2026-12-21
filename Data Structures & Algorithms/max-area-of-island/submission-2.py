class UF:
    def __init__(self, n):
        self.n = n
        self.parents = []
        for i in range(n):
            self.parents.append(i)

    def find(self, i):
        if self.parents[i] == i:
            return i
        else:
            return self.find(self.parents[i])

    def union(self, i, j):
        par_i = self.find(i)
        par_j = self.find(j)

        if par_i == par_j:
            return
        self.parents[par_i] = par_j

    def find_max(self):
        map = defaultdict(int)
        for i in range(self.n):
            par = self.find(i)
            map[par] += 1

        return max(map.values())

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        uf = UF(m * n)
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                if i - 1 >= 0 and grid[i-1][j] == 1:
                    vali = i * n + j
                    valj = (i-1) * n + j
                    uf.union(vali, valj)
                if j - 1 >= 0 and grid[i][j-1] == 1:
                    vali = i * n + j
                    valj = i * n + j - 1
                    uf.union(vali, valj)

        map = defaultdict(int)
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                par = uf.find(i * n + j)
                map[par] += 1

        return max(map.values(), default=0)
        
