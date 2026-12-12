# ──────────────────────────────────────────────────
# Problem  : 96. Unique Binary Search Trees
# Difficulty: Medium
# Tags     : Math, Dynamic Programming, Tree, Binary Search Tree, Binary Tree
# Link     : https://leetcode.com/problems/unique-binary-search-trees/
# Runtime  : 0 ms (beats 100%)
# Memory   : 11992000 (beats 96%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def numTrees(self, n):
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1
        for i in range(2, n + 1):
            for j in range(1, i + 1):
                dp[i] += dp[j - 1] * dp[i - j]
        return dp[n]
        