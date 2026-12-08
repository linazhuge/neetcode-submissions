import math

class Solution:
    def imageSmoother(self, img: list[list[int]]) -> list[list[int]]:
        newImg = [[0] * len(img[0]) for _ in range(len(img))]
        for i in range(len(img)):
            for j in range(len(img[0])):
                count = 0
                total = 0
                for ni in range(i-1, i+2):
                    for nj in range(j-1, j+2):
                        if 0 <= ni < len(img) and 0 <= nj < len(img[0]):
                            count += 1
                            total += img[ni][nj]
                newImg[i][j] = math.floor(total/count)

        return newImg