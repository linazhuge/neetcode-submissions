class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = []
        res.append(intervals[0].copy())

        for i in range(1, len(intervals)):
            last = res[-1]
            curr = intervals[i]
            if curr[0] <= last[1]:
                last[1] = max(curr[1], last[1])
            else:
                res.append(curr.copy())

        return res