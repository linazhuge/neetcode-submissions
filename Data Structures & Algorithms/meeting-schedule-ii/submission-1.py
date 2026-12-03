"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0
        numRooms = 1

        # time it's done, room number
        pq = [(-1, 1)]

        intervals.sort(key=lambda x : x.start)
        for i in intervals:
            if pq[0][0] > i.start:
                numRooms += 1
                heapq.heappush(pq, (i.end, numRooms))
            else:
                _, room = heapq.heappop(pq)
                heapq.heappush(pq, (i.end, room))

        return numRooms
