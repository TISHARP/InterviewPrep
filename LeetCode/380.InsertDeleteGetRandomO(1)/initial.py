import random

class RandomizedSet:

    def __init__(self):
        self.keys = []
        self.pos = {}

    def insert(self, val: int) -> bool:
        if val not in self.keys:
            self.pos[val] = len(self.keys)
            self.keys.append(val)
            return True
        return False

    def remove(self, val: int) -> bool:
        if val in self.pos:
            idx = self.pos.pop(val)
            last_key = self.keys.pop()
            if idx < len(self.keys):
                self.keys[idx] = last_key
                self.pos[last_key] = idx
            return True
        return False

    def getRandom(self) -> int:
        return random.choice(self.keys)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()