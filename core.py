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

# =====================================================================
# PART 4 - Greedy
# =====================================================================
def greedy_select(items, capacity):
    ordered = merge_sort(
        items,
        key=lambda item: -(item["value"] / item["weight"])
    )

    chosen_ids = []
    total_value = 0
    total_weight = 0

    for item in ordered:
        if total_weight + item["weight"] <= capacity:
            chosen_ids.append(item["id"])
            total_value += item["value"]
            total_weight += item["weight"]

    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack
# =====================================================================
def dp_select(items, capacity):
    n = len(items)

    best = [
        [0] * (capacity + 1)
        for _ in range(n + 1)
    ]

    # Build the dynamic programming table
    for i in range(1, n + 1):
        item = items[i - 1]
        weight = item["weight"]
        value = item["value"]

        for c in range(capacity + 1):
            best[i][c] = best[i - 1][c]

            if weight <= c:
                take = best[i - 1][c - weight] + value

                if take > best[i][c]:
                    best[i][c] = take

    # Backtrack to recover the selected items
    chosen_ids = []
    total_weight = 0
    c = capacity

    for i in range(n, 0, -1):
        if best[i][c] != best[i - 1][c]:
            item = items[i - 1]

            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            c -= item["weight"]

    chosen_ids.reverse()

    return chosen_ids, best[n][capacity], total_weight


# =====================================================================
# PART 6 - Graphs
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor, weight in graph.get(current, []):
            # Ignore the blocked edge in both directions
            if blocked_edge is not None:
                u, v = blocked_edge

                if (
                    (current == u and neighbor == v)
                    or (current == v and neighbor == u)
                ):
                    continue

            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def dijkstra(graph, start):
    dist = {start: 0}
    prev = {start: None}

    heap = MinHeap()
    heap.push(0, start)

    while len(heap) > 0:
        current_dist, current = heap.pop()

        # Ignore outdated heap entries
        if current_dist > dist[current]:
            continue

        for neighbor, weight in graph.get(current, []):
            new_dist = current_dist + weight

            if new_dist < dist.get(neighbor, float("inf")):
                dist[neighbor] = new_dist
                prev[neighbor] = current
                heap.push(new_dist, neighbor)

    return dist, prev


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []

    path = []

    while target is not None:
        path.append(target)
        target = prev[target]

    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    parent = {node: node for node in nodes}
    rank = {node: 0 for node in nodes}

    # Find the root with path compression
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])

        return parent[node]

    # Merge two components using union by rank
    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        if root_u == root_v:
            return False

        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v

        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u

        else:
            parent[root_v] = root_u
            rank[root_u] += 1

        return True

    ordered_edges = merge_sort(
        edges,
        key=lambda edge: edge[2]
    )

    tree_edges = []
    total_cost = 0

    for u, v, cost in ordered_edges:
        if union(u, v):
            tree_edges.append((u, v, cost))
            total_cost += cost

            if len(tree_edges) == len(nodes) - 1:
                break

    return tree_edges, total_cost


# =====================================================================
# PART 7 - String matching
# =====================================================================
def kmp_search(text, pattern):
    if not pattern:
        return []

    m = len(pattern)
    n = len(text)

    fail = [0] * m
    length = 0
    i = 1

    # Build the failure table
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            fail[i] = length
            i += 1

        elif length > 0:
            length = fail[length - 1]

        else:
            fail[i] = 0
            i += 1

    # Search the text using the failure table
    matches = []
    i = 0
    j = 0

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == m:
                matches.append(i - m)
                j = fail[j - 1]

        elif j > 0:
            j = fail[j - 1]

        else:
            i += 1

    return matches


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(
        dist[order[i]][order[(i + 1) % len(order)]]
        for i in range(len(order))
    )


def tour_brute_force(start, stops, dist):
    if not stops:
        return [start], 0

    best_order = None
    best_cost = float("inf")

    # Try every possible ordering of the stops
    for permutation in permutations(stops):
        order = [start] + list(permutation)
        cost = tour_cost(order, dist)

        if cost < best_cost:
            best_order = order
            best_cost = cost

    return best_order, best_cost


def tour_heuristic(start, stops, dist):
    if not stops:
        return [start], 0

    order = [start]
    unvisited = list(stops)
    current = start

    # Step 1: Nearest neighbor
    while unvisited:
        closest = unvisited[0]

        for stop in unvisited:
            if dist[current][stop] < dist[current][closest]:
                closest = stop

        order.append(closest)
        unvisited.remove(closest)
        current = closest

    best_cost = tour_cost(order, dist)

    # Step 2: Improve the route using 2-opt
    improved = True

    while improved:
        improved = False

        for i in range(1, len(order) - 1):
            for j in range(i + 1, len(order)):
                candidate = (
                    order[:i]
                    + order[i:j + 1][::-1]
                    + order[j + 1:]
                )

                cost = tour_cost(candidate, dist)

                if cost < best_cost:
                    order = candidate
                    best_cost = cost
                    improved = True

    return order, best_cost


# =====================================================================
# GIVEN - timing helper for the speed report
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None

    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best

    return best

