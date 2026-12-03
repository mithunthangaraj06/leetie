# ──────────────────────────────────────────────────
# Problem  : 1203. Sort Items by Groups Respecting Dependencies
# Difficulty: Hard
# Tags     : Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort, Directed Acyclic Graph
# Link     : https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
# Runtime  : 132 ms (beats 21%)
# Memory   : 36872000 (beats 7%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────




class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_adj = defaultdict(list)
        item_indeg = [0] * n

        group_adj = defaultdict(set)
        group_indeg = [0] * total_groups

        for curr in range(n):
            curr_g = group[curr]
            for prev in beforeItems[curr]:
                prev_g = group[prev]

                item_adj[prev].append(curr)
                item_indeg[curr] += 1

                if prev_g != curr_g and curr_g not in group_adj[prev_g]:
                    group_adj[prev_g].add(curr_g)
                    group_indeg[curr_g] += 1

        def topo_sort(nodes, adj, indeg):
            q = deque([u for u in nodes if indeg[u] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == len(nodes) else []

        sorted_items = topo_sort(range(n), item_adj, item_indeg)
        if not sorted_items:
            return []

        sorted_groups = topo_sort(range(total_groups), group_adj, group_indeg)
        if not sorted_groups:
            return []

        grouped_items = defaultdict(list)
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        ans = []
        for g in sorted_groups:
            ans.extend(grouped_items[g])
        return ans