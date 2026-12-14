from bisect import bisect_left, bisect_right

class Solution:
    def fullBloomFlowers(self, flowers: list[list[int]], people: list[int]) -> list[int]:
        starts = flowers.copy()
        starts.sort()
        ends = flowers.copy()
        ends.sort(key=lambda x: x[1])

        res = []
        for p in people:
            left_out = bisect_left(ends, p, key=lambda x : x[1])
            right_out = bisect_right(starts, p, key=lambda x : x[0])
            res.append(right_out - left_out)

        return res