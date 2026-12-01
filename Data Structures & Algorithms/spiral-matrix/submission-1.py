class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        dirMap = {}
        dirMap[(0, 1)] = (1, 0)    # right -> down
        dirMap[(1, 0)] = (0, -1)   # down  -> left
        dirMap[(0, -1)] = (-1, 0)  # left  -> up
        dirMap[(-1, 0)] = (0, 1)   # up    -> right

        visited = [[False] * len(matrix[0]) for _ in range(len(matrix))]
        d = (0, 1)

        arr = []
        x, y = 0, 0
        while len(arr) < len(matrix) * len(matrix[0]):
            if x >= len(matrix) or y >= len(matrix[0]) or x < 0 or y < 0 or visited[x][y]:
                x -= d[0]
                y -= d[1]
                d = dirMap[d]
                x += d[0]
                y += d[1]
            else:
                arr.append(matrix[x][y])
                visited[x][y] = True
                x += d[0]
                y += d[1]

        return arr