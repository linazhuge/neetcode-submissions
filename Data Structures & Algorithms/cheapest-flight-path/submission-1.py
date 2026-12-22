class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        neighbours = defaultdict(list)
        for from_i, to_i, price_i in flights:
            neighbours[from_i].append((to_i, price_i))

        pq = [(0, src, 0)]
        min_flights = [float('inf')] * n    # fewest flights used to reach each node so far

        while pq:
            price, node, used = heapq.heappop(pq)
            if node == dst:
                return price
            if used >= min_flights[node] or used > k:
                continue
            min_flights[node] = used

            for to_i, price_i in neighbours[node]:
                heapq.heappush(pq, (price + price_i, to_i, used + 1))

        return -1