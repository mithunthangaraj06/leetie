# ──────────────────────────────────────────────────
# Problem  : 3872. Longest Arithmetic Sequence After Changing At Most One Element
# Difficulty: Medium
# Tags     : Array, Enumeration
# Link     : https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Runtime  : 1269 ms (beats 75%)
# Memory   : 29596000 (beats 0%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        left_diff = [None] * n
        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            if left_diff[i - 1] == d:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
            left_diff[i] = d

        right = [1] * n
        right_diff = [None] * n
        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            if right_diff[i + 1] == d:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
            right_diff[i] = d

        ans = max(max(left), max(right))
        if n > 2:
            ans = max(ans, 1 + right[1], 1 + left[n - 2])

        for i in range(1, n - 1):
            ans = max(ans, 1 + left[i - 1], 1 + right[i + 1])
            diff_total = nums[i + 1] - nums[i - 1]
            if diff_total % 2 == 0:
                d = diff_total // 2
                l_len = left[i - 1] if (i - 1 == 0 or left_diff[i - 1] == d) else 1
                r_len = right[i + 1] if (i + 1 == n - 1 or right_diff[i + 1] == d) else 1
                ans = max(ans, l_len + 1 + r_len)

        return ans