class MedianFinder:

    def __init__(self):
        # top is largest
        self.smaller = [100001]

        # top is smallest
        self.larger = [100001]

    def addNum(self, num: int) -> None:
        if num > self.larger[0]:
            heapq.heappush(self.larger, num)
        else:
            heapq.heappush(self.smaller, -num)

        if len(self.larger) > len(self.smaller):
            t = heapq.heappop(self.larger)
            heapq.heappush(self.smaller, -t)
        if len(self.smaller) > len(self.larger) + 1:
            t = heapq.heappop(self.smaller)
            heapq.heappush(self.larger, -t)

    def findMedian(self) -> float:
        if len(self.smaller) > len(self.larger):
            return -self.smaller[0]

        else:
            return (-self.smaller[0] + self.larger[0]) / 2
        