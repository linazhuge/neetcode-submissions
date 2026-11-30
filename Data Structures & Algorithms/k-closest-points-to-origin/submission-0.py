class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        for p in points:
            heapq.heappush(pq, (math.sqrt(p[0] ** 2 + p[1] ** 2), p))

        arr = []
        for i in range(k):
            arr.append(heapq.heappop(pq)[1])

        return arr

        