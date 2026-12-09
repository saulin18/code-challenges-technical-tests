from collections import defaultdict

class VectorClock:
    """Track causal ordering of events in a distributed system."""

    def __init__(self, node_id: str):
        self.node_id = node_id
        self.clock: dict[str, int] = defaultdict(int)

    def increment(self):
        """Called when this node performs a local event."""
        self.clock[self.node_id] += 1
        return dict(self.clock)

    def update(self, other_clock: dict[str, int]):
        """Called when receiving a message — merge clocks."""
        for node, time in other_clock.items():
            self.clock[node] = max(self.clock[node], time)
        self.clock[self.node_id] += 1

    def is_before(self, other: "VectorClock") -> bool:
        """Returns True if self happened-before other."""
        return (
            all(self.clock.get(k, 0) <= other.clock.get(k, 0) for k in self.clock) and
            self.clock != other.clock
        )

    def is_concurrent(self, other: "VectorClock") -> bool:
        """Returns True if events are concurrent (no causal relationship)."""
        return not self.is_before(other) and not other.is_before(self)

# Usage
a = VectorClock("A")
b = VectorClock("B")

a.increment()       # A: {A:1}
a.increment()       # A: {A:2}

# A sends message to B
b.update(a.clock)   # B: {A:2, B:1}
b.increment()       # B: {A:2, B:2}

# Detect concurrent events
a.increment()       # A: {A:3}
print(a.is_concurrent(b))   # True — A:3 and B:2 are concurrent