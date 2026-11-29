class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        indexStk = []
        heightStk = []
        maxH = 0
        for i, height in enumerate(heights):
            lasti = i
            while indexStk and heightStk[-1] > height:
                hS = heightStk.pop()
                iS = indexStk.pop()
                print((i - iS) * hS)
                maxH = max((i - iS) * hS, maxH)
                lasti = iS

            indexStk.append(lasti)
            heightStk.append(height)

        while indexStk:
            hS = heightStk.pop()
            iS = indexStk.pop()
            maxH = max((len(heights) - iS) * hS, maxH)

        return maxH