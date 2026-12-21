#!/usr/bin/env python3
"""
data_structures_practice.py
Original practice exercises — MIT 6.100L, Structured Types & Program Efficiency

Not a course problem-set solution. Written independently to exercise:
a linked list built from scratch, a stack and queue built on Python
lists, and a direct Big-O comparison between two approaches to the
same problem (deduplication).

Run directly: python3 data_structures_practice.py
"""

import time


# ─────────────────────────────────────────────────────────────
# Linked list from scratch — Python has no built-in linked list;
# building one is the clearest way to internalize what a list
# actually costs under the hood versus what Python's built-in
# list (a dynamic array) costs.
# ─────────────────────────────────────────────────────────────

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """Singly linked list. append(): O(n) here because we walk to the
    tail each time (no tail pointer kept) — a design trade-off made
    explicit, not hidden."""

    def __init__(self):
        self.head = None

    def append(self, value) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:        # O(n) walk to the tail
            current = current.next
        current.next = new_node

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        return sum(1 for _ in self)

    def __str__(self):
        return " -> ".join(str(v) for v in self) or "(empty)"


# ─────────────────────────────────────────────────────────────
# Stack and queue built on Python's list — demonstrating that a
# data structure is defined by its ACCESS PATTERN, not by a
# unique underlying implementation.
# ─────────────────────────────────────────────────────────────

class Stack:
    """LIFO — push/pop both at the same end, both O(1) amortized."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def is_empty(self) -> bool:
        return len(self._items) == 0


class Queue:
    """
    FIFO using two stacks. enqueue is O(1); dequeue is amortized O(1)
    because each element moves from in_stack to out_stack exactly once
    over its lifetime, even though a single dequeue can look like O(n).
    """

    def __init__(self):
        self._in_stack = []
        self._out_stack = []

    def enqueue(self, item):
        self._in_stack.append(item)

    def dequeue(self):
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())
        if not self._out_stack:
            raise IndexError("dequeue from empty queue")
        return self._out_stack.pop()


# ─────────────────────────────────────────────────────────────
# Big-O made concrete: two ways to deduplicate a list.
# ─────────────────────────────────────────────────────────────

def dedupe_quadratic(items: list) -> list:
    """O(n^2): for each item, scan the growing result list to check membership."""
    result = []
    for item in items:
        if item not in result:         # 'in' on a list is O(n) -> O(n) * O(n) = O(n^2)
            result.append(item)
    return result


def dedupe_linear(items: list) -> list:
    """O(n): a set gives O(1) average membership checks."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:           # 'in' on a set is O(1) average
            seen.add(item)
            result.append(item)
    return result


def _self_test():
    ll = LinkedList()
    for v in [1, 2, 3]:
        ll.append(v)
    assert str(ll) == "1 -> 2 -> 3"
    assert len(ll) == 3

    s = Stack()
    s.push(1); s.push(2); s.push(3)
    assert [s.pop(), s.pop(), s.pop()] == [3, 2, 1]        # LIFO order

    q = Queue()
    q.enqueue(1); q.enqueue(2); q.enqueue(3)
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == [1, 2, 3]  # FIFO order

    small = [1, 2, 2, 3, 1, 4, 3, 5]
    assert dedupe_quadratic(small) == dedupe_linear(small) == [1, 2, 3, 4, 5]

    # Mostly-unique data: the growing result list in dedupe_quadratic
    # must be scanned on every 'in' check, so its cost depends on how
    # many UNIQUE values accumulate, not just total input length.
    data = list(range(8000)) + list(range(4000))   # 12,000 items, 8,000 unique

    t0 = time.perf_counter()
    dedupe_quadratic(data)
    quad_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    dedupe_linear(data)
    lin_time = time.perf_counter() - t0

    print(f"dedupe_quadratic on {len(data)} items (~8,000 unique): {quad_time:.4f}s")
    print(f"dedupe_linear on {len(data)} items (~8,000 unique):    {lin_time:.4f}s")
    print(f"Linear was ~{quad_time / max(lin_time, 1e-9):.0f}x faster on this input")
    print("All self-tests passed.")


if __name__ == "__main__":
    _self_test()
