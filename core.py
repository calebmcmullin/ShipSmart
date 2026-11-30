"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""


from collections import deque
from itertools import permutations
import time

# =====================================================================
# PART 1 - Hash table lookup
# =====================================================================
def build_index(records, key):
    index = {}
    duplicates = []
    seen_duplicates = set()

    for record in records:
        value = record[key]

        if value not in index:
            index[value] = record
        elif value not in seen_duplicates:
            duplicates.append(value)
            seen_duplicates.add(value)

    return index, duplicates


# =====================================================================
# PART 2 - Merge sort and binary search
# =====================================================================
def merge_sort(items, key=lambda x: x):
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = 0
    j = 0

    # Merge both halves while preserving stability
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def lower_bound(sorted_items, target, key=lambda x: x):
    lo = 0
    hi = len(sorted_items)

    while lo < hi:
        mid = (lo + hi) // 2

        if key(sorted_items[mid]) < target:
            lo = mid + 1
        else:
            hi = mid

    return lo


# =====================================================================
# PART 3 - Priority queue (binary min-heap)
# =====================================================================
class MinHeap:
    def __init__(self):
        self._a = []
        self._count = 0

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        self._a.append((priority, self._count, item))
        self._count += 1

        i = len(self._a) - 1

        # Bubble up
        while i > 0:
            parent = (i - 1) // 2

            if self._a[i][:2] >= self._a[parent][:2]:
                break

            self._a[i], self._a[parent] = (
                self._a[parent], self._a[i]
            )

            i = parent

    def peek(self):
        if not self._a:
            raise IndexError("Heap is empty")

        priority, _, item = self._a[0]
        return priority, item

    def pop(self):
        if not self._a:
            raise IndexError("Heap is empty")

        priority, _, item = self._a[0]
        last = self._a.pop()

        if self._a:
            self._a[0] = last
            i = 0

            # Bubble down
            while True:
                left = 2 * i + 1
                right = 2 * i + 2
                smallest = i

                if left < len(self._a):
                    if self._a[left][:2] < self._a[smallest][:2]:
                        smallest = left

                if right < len(self._a):
                    if self._a[right][:2] < self._a[smallest][:2]:
                        smallest = right

                if smallest == i:
                    break

                self._a[i], self._a[smallest] = (
                    self._a[smallest], self._a[i]
                )

                i = smallest

        return priority, item


