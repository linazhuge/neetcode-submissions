class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        taskmap = {}
        for t in tasks:
            if t in taskmap:
                taskmap[t] += 1
            else:
                taskmap[t] = 1

        canGo = []
        # map from timestamp to (num events, key)
        goLater = {}
        
        for key in taskmap:
            heapq.heappush(canGo, (-taskmap[key], key))

        i = 0
        while canGo or goLater:
            if i in goLater:
                t = goLater[i]
                del goLater[i]
                heapq.heappush(canGo, (-t[0], t[1]))
            
            if canGo:
                taskCount, taskKey = heapq.heappop(canGo)
                taskCount = -taskCount

                taskCount -= 1
                if taskCount > 0:
                    goLater[i + n + 1] = (taskCount, taskKey)
            i += 1

        return i



