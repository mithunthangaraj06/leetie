# ──────────────────────────────────────────────────
# Problem  : 89. Gray Code
# Difficulty: Medium
# Tags     : Math, Backtracking, Bit Manipulation
# Link     : https://leetcode.com/problems/gray-code/
# Runtime  : 0 ms (beats 0%)
# Memory   : 12176000 (beats 0%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def grayCode(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        return [i ^ (i >> 1) for i in range(1 << n)]