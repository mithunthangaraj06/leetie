# ──────────────────────────────────────────────────
# Problem  : 90. Subsets II
# Difficulty: Medium
# Tags     : Array, Backtracking, Bit Manipulation
# Link     : https://leetcode.com/problems/subsets-ii/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12284000 (beats 93%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def subsetsWithDup(self, nums):
        nums.sort()
        res = []
        
        def backtrack(start, path):
            res.append(list(path))
            for i in xrange(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()
                
        backtrack(0, [])
        return res