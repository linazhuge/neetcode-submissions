class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        inNodes = [0] * numCourses
        for p in prerequisites:
            a, b = p
            inNodes[a] += 1

        adjList = [[] for _ in range(numCourses)]
        for p in prerequisites:
            a, b = p
            adjList[b].append(a)
        
        pq = []
        order = []
        for i in range(numCourses):
            if inNodes[i] == 0:
                heapq.heappush(pq, i)

        while pq:
            node = heapq.heappop(pq)
            order.append(node)
            for n in adjList[node]:
                inNodes[n] -= 1
                if inNodes[n] == 0:
                    heapq.heappush(pq, n)

        if len(order) == numCourses:
            return order
        else:
            return []
            