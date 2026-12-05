class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = [[] for _ in range(n)]
        for time in times:
            u, v, t = time
            adjList[u - 1].append((v - 1, t))

        dist = [math.inf] * n
        dist[k-1] = 0
        visited = [False] * n
        visited[k-1] = True

        pq = []
        for dest in adjList[k-1]:
            v, t = dest
            heapq.heappush(pq, (t, v))

        while pq:
            t, v = heapq.heappop(pq)
            if visited[v]:
                continue
            visited[v] = True
            dist[v] = min(dist[v], t)
            for node in adjList[v]:
                heapq.heappush(pq, (dist[v] + node[1], node[0]))

        for v in visited:
            if v == False:
                return -1

        return max(dist)