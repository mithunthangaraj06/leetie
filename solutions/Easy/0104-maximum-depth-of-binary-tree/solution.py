# ──────────────────────────────────────────────────
# Problem  : 104. Maximum Depth of Binary Tree
# Difficulty: Easy
# Tags     : Tree, Depth-First Search, Breadth-First Search, Binary Tree
# Link     : https://leetcode.com/problems/maximum-depth-of-binary-tree/
# Runtime  : 12 ms (beats 54%)
# Memory   : 24668000 (beats 76%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def maxDepth(self, root):
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))