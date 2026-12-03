import heapq
class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        pq = []
        intervals.sort()

        for interval in intervals:
            if pq and interval[0] > pq[0]:
                heapq.heappop(pq)
            heapq.heappush(pq, interval[1])
            
        return len(pq)