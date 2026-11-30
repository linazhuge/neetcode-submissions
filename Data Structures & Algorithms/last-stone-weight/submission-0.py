class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        pq = []

        for stone in stones:
            heapq.heappush(pq, -stone)

        while len(pq) >= 2:
            x = -heapq.heappop(pq)
            y = -heapq.heappop(pq)
            print(x, y)
            if x == y:
                continue
            heapq.heappush(pq, y - x)

        if len(pq) == 1:
            return -pq[0]
        else:
            return 0