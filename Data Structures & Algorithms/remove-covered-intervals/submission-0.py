class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))
        count = 0

        furthest = -1
        for interval in intervals:
            if interval[1] <= furthest:
                continue
            count += 1
            furthest = interval[1]

        return count