class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        counts = {}
        for card in hand:
            if card in counts:
                counts[card] += 1
            else:
                counts[card] = 1
            
        pq = []
        for key in counts:
            heapq.heappush(pq, key)

        while pq:
            key = heapq.heappop(pq)
            if counts[key] == 0:
                continue
            for i in range(key, key + groupSize):
                if i not in counts or counts[i] <= 0:
                    return False
                counts[i] -= 1
            heapq.heappush(pq, key)
        return True