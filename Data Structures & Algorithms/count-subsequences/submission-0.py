class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        arr = [[0] * len(s) for _ in range(len(t))]

        for i, c1 in enumerate(s):
            for j, c2 in enumerate(t):  
                if i == 0:
                    arr[j][i] = 0
                else:
                    arr[j][i] = arr[j][i-1]

                if c1 == c2:
                    if j == 0:
                        arr[j][i] += 1
                    elif arr[j-1][i] != 0:
                        arr[j][i] += arr[j-1][i-1]
                        
        return arr[-1][-1]
