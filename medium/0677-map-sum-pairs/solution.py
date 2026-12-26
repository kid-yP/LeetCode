class MapSum:
    def __init__(self):
        self.root = {}
        self.values = {}

    def insert(self, key: str, val: int) -> None:
        delta = val - self.values.get(key, 0)
        self.values[key] = val

        node = self.root
        for ch in key:
            if ch not in node:
                node[ch] = {}
            node = node[ch]
            node['#'] = node.get('#', 0) + delta

    def sum(self, prefix: str) -> int:
        node = self.root
        for ch in prefix:
            if ch not in node:
                return 0
            node = node[ch]
        return node.get('#', 0)


# Your MapSum object will be instantiated and called as such:
# obj = MapSum()
# obj.insert(key,val)
# param_2 = obj.sum(prefix)