from collections import OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        # key to freq
        self.key_to_freq = {}
        # key to OrderedDict of key -> val
        self.map = {}
        self.min_val = 0
        self.capacity = capacity
        self.size = 0

    def get(self, key: int) -> int:
        if key not in self.key_to_freq:
            return -1
        freq = self.key_to_freq[key]
        val = self.map[freq][key]
        del self.map[freq][key]

        # if the previous frequency is now empty
        if self.min_val == freq and len(self.map[freq]) == 0:
            self.min_val += 1
            del self.map[freq]

        # if the new frequency doesn't exist
        if freq + 1 not in self.map:
            self.map[freq + 1] = OrderedDict()
        
        self.map[freq + 1][key] = val
        self.key_to_freq[key] = freq + 1
        return self.map[freq + 1][key]

    def put(self, key: int, value: int) -> None:
        if key not in self.key_to_freq and self.capacity == self.size:
            evict_key, evict_val = self.map[self.min_val].popitem(last=False)
            self.size -= 1
            del self.key_to_freq[evict_key]
            if len(self.map[self.min_val]) == 0:
                del self.map[self.min_val]

        if key in self.key_to_freq:
            self.get(key)
            freq = self.key_to_freq[key]
            self.map[freq][key] = value
        else:
            self.size += 1
            self.min_val = 1
            if 1 not in self.map:
                self.map[1] = OrderedDict()
            self.map[1][key] = value
            self.key_to_freq[key] = 1
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)