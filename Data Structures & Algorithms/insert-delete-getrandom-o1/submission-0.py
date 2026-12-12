class RandomizedSet:

    def __init__(self):
        self.positions = {}
        self.lst = []

    def insert(self, val: int) -> bool:
        if val in self.positions:
            return False
        self.lst.append(val)
        self.positions[val] = len(self.lst) - 1
        return True

    def remove(self, val: int) -> bool:
        if val not in self.positions:
            return False
        
        pos = self.positions[val]
        if pos != len(self.lst) - 1:
            self.positions[self.lst[-1]] = pos
        temp = self.lst[pos]
        self.lst[pos] = self.lst[len(self.lst) - 1]
        self.lst[len(self.lst) - 1] = temp
        self.lst.pop()
        del self.positions[val]
        return True

    def getRandom(self) -> int:
        pos = random.randint(0, len(self.lst) - 1)
        return self.lst[pos]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()