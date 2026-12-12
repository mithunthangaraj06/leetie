# ──────────────────────────────────────────────────
# Problem  : 3732. Maximum Product of Three Elements After One Replacement
# Difficulty: Medium
# Tags     : Array, Math, Greedy, Sorting
# Link     : https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Runtime  : 142 ms (beats 74%)
# Memory   : 22320000 (beats 32%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        return max(
            100000 * nums[-1] * nums[-2],
            100000 * nums[0] * nums[1],
            100000 * abs(nums[0]) * nums[-1]
        )