# ──────────────────────────────────────────────────
# Problem  : 2097. Valid Arrangement of Pairs
# Difficulty: Hard
# Tags     : Array, Depth-First Search, Graph Theory, Eulerian Circuit, Eulerian Path, Semi-Eulerian Graph
# Link     : https://leetcode.com/problems/valid-arrangement-of-pairs/
# Runtime  : 746 ms (beats 31%)
# Memory   : 81972000 (beats 69%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        out_degree = defaultdict(int)
        in_degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break

        route = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if graph[curr]:
                stack.append(graph[curr].pop())
            else:
                route.append(stack.pop())

        route.reverse()
        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]