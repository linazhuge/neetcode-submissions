class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        tArr = []
        for j in range(len(matrix[0])):
            tArr.append([])
            for i in range(len(matrix)):
                tArr[-1].append(matrix[i][j])

        return tArr