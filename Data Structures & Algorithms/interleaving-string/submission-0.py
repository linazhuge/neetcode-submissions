class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        m = len(s1)
        n = len(s2)

        # i: number of letters used in s1
        # j: number of letters used in s2
        # i + j: number of letters of s3
        arr = [[False] * (n + 1) for _ in range (m + 1)]

        arr[0][0] = True

        for i in range(m):
            arr[i + 1][0] = arr[i][0] and s1[i] == s3[i]

        for j in range(n):
            arr[0][j + 1] = arr[0][j] and s2[j] == s3[j]

        for i in range(m):
            for j in range(n):
                arr[i+1][j+1] = (arr[i][j+1] and s1[i] == s3[i + j + 1]) or (arr[i+1][j] and s2[j] == s3[i + j + 1])

        return arr[m][n]