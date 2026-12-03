class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i = 0
        res = []
        start = newInterval[0]
        end = newInterval[1]
        while i < len(intervals):
            if intervals[i][0] > newInterval[0]:
                break
            elif intervals[i][1] < newInterval[0]:
                res.append(intervals[i])
                i += 1
            else:
                start = min(intervals[i][0], start)
                end = max(intervals[i][1], end)
                i += 1

        while i < len(intervals):
            if intervals[i][0] <= end:
                end = max(end, intervals[i][1])
                i += 1
            else:
                break

        res.append([start, end])

        while i < len(intervals):
            res.append(intervals[i])
            i += 1
    
        return res

