class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        dirMap = {}
        dirMap[(1, 0)] = (0, -1)
        dirMap[(0, -1)] = (-1, 0)
        dirMap[(-1, 0)] = (0, 1)
        dirMap[(0, 1)] = (1, 0)

        visited = [[False] * len(matrix[0]) for _ in range(len(matrix))]
        d = (1, 0)

        arr = []
        x, y = 0, 0
        while len(arr) < len(matrix[0]) * len(matrix):
            if x >= len(matrix[0]) or y >= len(matrix) or x < 0 or y < 0 or visited[y][x]:
                x -= d[0]
                y -= d[1]
                d = dirMap[d]
                x += d[0]
                y += d[1]
            else:
                arr.append(matrix[y][x])
                visited[y][x] = True
                x += d[0]
                y += d[1]

        return arr