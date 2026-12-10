# ──────────────────────────────────────────────────
# Problem  : 2295. Replace Elements in an Array
# Difficulty: Medium
# Tags     : Array, Hash Table, Simulation
# Link     : https://leetcode.com/problems/replace-elements-in-an-array/
# Runtime  : 89 ms (beats 38%)
# Memory   : 50384000 (beats 95%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        pos = {}
        for idx, val in enumerate(nums):
            pos[val] = idx

        for old_val, new_val in operations:
            idx = pos.pop(old_val)
            nums[idx] = new_val
            pos[new_val] = idx

        return nums