class SummaryRanges:

    def __init__(self):
        self.intervals = []

    def addNum(self, value: int) -> None:
        res = []
        prev = -2
        for interval in self.intervals:
            start, end = interval
            if start <= value <= end:
                res.append(interval)
            elif value == end + 1:
                res.append([start, value])
                end = value
            elif value == start - 1:
                if prev == value:
                    res[-1][1] = end
                else:
                    res.append([value, end])
            elif prev < value and start > value:
                res.append([value, value])
                res.append(interval)
                end = value
            else:
                res.append(interval)
            prev = end
    
        if prev < value - 1:
            res.append([value, value])
        
        self.intervals = res

    def getIntervals(self) -> list[list[int]]:
        return self.intervals


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()