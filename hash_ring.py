import hashlib
# Also consistent_hashing.py
class HashRing:
    def __init__(self, nodes: list[str], vnodes: int = 100) -> None:
        self.vnodes = vnodes
        self.ring: dict[int, str] = {}
        for n in nodes:
            self._add(n)
        self.sorted_keys = sorted(self.ring)

    def _hash(self, key: str) -> int:
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    def _add(self, node: str) -> None:
        for i in range(self.vnodes):                 # virtual nodes for even spread
            self.ring[self._hash(f"{node}:{i}")] = node

    def get_node(self, key: str) -> str:
        h = self._hash(key)
        for k in self.sorted_keys:
            if h <= k:
                return self.ring[k]
        return self.ring[self.sorted_keys[0]]        # wrap around the ring