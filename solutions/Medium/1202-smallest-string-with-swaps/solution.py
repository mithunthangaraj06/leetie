# ──────────────────────────────────────────────────
# Problem  : 1202. Smallest String With Swaps
# Difficulty: Medium
# Tags     : Array, Hash Table, String, Depth-First Search, Breadth-First Search, Union-Find, Sorting
# Link     : https://leetcode.com/problems/smallest-string-with-swaps/
# Runtime  : 194 ms (beats 57%)
# Memory   : 48412000 (beats 47%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from collections import defaultdict


class Solution:

  def smallestStringWithSwaps(self, s, pairs):
    parent = list(range(len(s)))

    def find(x):
      if parent[x] != x:
        parent[x] = find(parent[x])
      return parent[x]

    for a, b in pairs:
      parent[find(a)] = find(b)

    groups = defaultdict(list)
    for i in range(len(s)):
      groups[find(i)].append(i)

    res = list(s)
    for indices in groups.values():
      chars = sorted(s[i] for i in indices)
      for i, ch in zip(indices, chars):
        res[i] = ch

    return "".join(res)
